#!/bin/bash
# Notarize one prepared build, without re-signing or resubmitting its inputs.
set -euo pipefail
export LC_ALL=C
umask 077

if [[ $# != 2 || $(uname -s) != Darwin ]]; then
    echo "Usage (macOS): $0 WORK_DIRECTORY KEYCHAIN_PROFILE" >&2
    exit 2
fi
cd "$1"
profile=$2
if [[ $profile == --ci ]]; then
    [[ $PWD -ef ${RUNNER_TEMP:?}/apple && -f notary.p8 ]]
fi
mkdir .notary-lock || { echo 'Notarization work directory is already locked.' >&2; exit 1; }
trap 'rmdir .notary-lock' EXIT
[[ -n $profile && ! -e final ]]
shasum -a 256 -c inputs.sha256
shasum -a 256 submission.zip submission.pkg
version=$(cat version)
if [[ $profile == --ci && ${GITHUB_REF:-} == refs/tags/* ]]; then
    [[ $GITHUB_REF == "refs/tags/$version" ]]
    /usr/bin/python3 -I -B "${GITHUB_WORKSPACE:?}/.github/scripts/release_guard.py" --installer-version "$version" >/dev/null
else
    [[ $version =~ ^0\.0\.0-snapshot\.[0-9a-f]{40}(-dirty)?$ ]]
fi

mkdir -p notary
notarytool() {
    local action=$1
    shift
    if [[ $profile == --ci ]]; then
        xcrun notarytool "$action" --key "$PWD/notary.p8" --key-id "$APPLE_NOTARY_KEY_ID" \
            --issuer "$APPLE_NOTARY_ISSUER_ID" "$@" 2>/dev/null
    else
        xcrun notarytool "$action" --keychain-profile "$profile" "$@"
    fi
}

submit() {
    local kind=$1 receipt="notary/$1.submit.plist" id
    # Keep even an incomplete receipt. An interrupted upload may have reached Apple.
    if [[ ! -e $receipt ]]; then
        notarytool submit "submission.$kind" --output-format plist > "$receipt" || return 1
    fi
    if ! id=$(plutil -extract id raw -o - "$receipt" 2>/dev/null) ||
        [[ ! $id =~ ^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$ ]]; then
        echo "Missing submission ID for $kind. Recover it with notarytool history before resuming." >&2
        return 1
    fi
    printf '%s: %s\n' "$kind" "$id" >&2
    printf '%s\n' "$id"
}

zip_id=$(submit zip)
pkg_id=$(submit pkg)

wait_for_acceptance() {
    local kind=$1 id=$2 result="notary/$1.result.plist" status
    if ! notarytool wait "$id" --timeout 15m --output-format plist > "$result"; then
        notarytool info "$id" --output-format plist > "$result" || return 1
    fi
    status=$(plutil -extract status raw -o - "$result" 2>/dev/null) || return 1
    case $status in
        Accepted|Invalid|Rejected|'In Progress') printf '%s: %s (%s)\n' "$kind" "$status" "$id" >&2 ;;
        *) echo "Unexpected status for $kind" >&2; return 1 ;;
    esac
    if [[ $status != 'In Progress' ]]; then
        notarytool log "$id" > "notary/$kind.log.json" || return 1
    fi
    [[ $status == Accepted ]]
}

status=0
wait_for_acceptance zip "$zip_id" || status=1
wait_for_acceptance pkg "$pkg_id" || status=1
if [[ $profile == --ci ]]; then
    rm notary.p8
fi
if [[ $status != 0 ]]; then
    echo 'Notarization incomplete. Check the saved receipts and logs before resuming.' >&2
    exit 1
fi
shasum -a 256 -c inputs.sha256

# Apple issues tickets for standalone Mach-O code, even when a local assessment
# expects an application bundle. Match the accepted Apple log to each CodeDirectory.
python3 - "$zip_id" "$pkg_id" <<'PY'
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

proof = {}
for kind, uuid in zip(("zip", "pkg"), sys.argv[1:]):
    log = json.loads(Path(f"notary/{kind}.log.json").read_text())
    sha = digest(f"submission.{kind}")
    if log["status"] != "Accepted" or log["jobId"].lower() != uuid.lower() or log["sha256"].lower() != sha:
        raise SystemExit(f"Unmatched Apple log for {kind}")
    if log["issues"]:
        raise SystemExit(f"Apple reported issues for {kind}. Review the log before proceeding.")
    proof[kind] = {"uuid": uuid, "sha256": sha, "status": "Accepted", "issues": 0}
    tickets = {(entry.get("arch"), entry["cdhash"], entry["path"]) for entry in log["ticketContents"]}
    for arch, cpu in (("arm64", "arm64"), ("amd64", "x86_64")):
        if kind == "zip":
            binary = f"signed/{arch}/clisati"
            path = f"submission.zip/{arch}/clisati"
        else:
            binary = "universal/clisati"
            path = "submission.pkg/component.pkg Contents/Payload/usr/local/bin/clisati"
        metadata = subprocess.run(
            ["codesign", "--display", "--arch", cpu, "--verbose=4", binary],
            check=True, capture_output=True, text=True,
        ).stderr
        cdhash = next(line.removeprefix("CDHash=") for line in metadata.splitlines() if line.startswith("CDHash="))
        if not re.fullmatch("[0-9a-f]{40}", cdhash) or (cpu, cdhash, path) not in tickets:
            raise SystemExit(f"Missing Apple ticket for {path} ({cpu}, {cdhash})")
        proof[kind][cpu] = {"cdhash": cdhash, "binary": digest(binary)}
        print(f"Apple ticket verified: {path} ({cpu}, {cdhash})")
Path("tickets.json").write_text(json.dumps(proof, indent=2) + "\n")
PY

staged=$(mktemp -d ./final.XXXXXXXX)
pkg="$staged/clisati_${version}_darwin_universal.pkg"
cp submission.pkg "$pkg"
if [[ $profile == --ci ]]; then
    echo 'Stapling and validating the PKG ticket'
    xcrun stapler staple "$pkg" >/dev/null 2>&1
    xcrun stapler validate "$pkg" >/dev/null 2>&1
else
    xcrun stapler staple "$pkg"
    xcrun stapler validate "$pkg"
fi
pkgutil --check-signature "$pkg"
spctl --assess --type install --verbose=4 "$pkg"

for arch in arm64 amd64; do
    binary="signed/$arch/clisati"
    codesign --verify --strict --verbose=2 "$binary"
    archive_root=$(mktemp -d ./archive.XXXXXXXX)
    install -m 0755 "$binary" "$archive_root/clisati"
    install -m 0644 LICENSE THIRD_PARTY_NOTICES.md README.md "$archive_root/"
    archive="$staged/clisati_${version}_darwin_${arch}.tar.gz"
    /usr/bin/tar -czf "$archive" --format ustar --uid 0 --gid 0 --uname root --gname root \
        --no-mac-metadata -C "$archive_root" clisati LICENSE THIRD_PARTY_NOTICES.md README.md
    /usr/bin/tar -xOf "$archive" clisati | cmp - "$binary"
done

(cd "$staged" && shasum -a 256 ./*.tar.gz ./*.pkg | sed 's|  \./|  |' > checksums.txt && shasum -a 256 -c checksums.txt)
mv "$staged" final
printf 'Final artifacts: %s/final\n' "$PWD"
