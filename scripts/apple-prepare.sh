#!/bin/bash
# Build and sign a local Clisati snapshot. Prints the work directory on stdout.
set -euo pipefail
export LC_ALL=C
umask 077

if [[ $# != 3 || $(uname -s) != Darwin ]]; then
    echo "Usage (macOS): $0 APPLICATION_SHA1 INSTALLER_SHA1 TEAM_ID" >&2
    exit 2
fi
application_sha=$1
installer_sha=$2
team=$3
[[ $application_sha =~ ^[0-9A-F]{40}$ && $installer_sha =~ ^[0-9A-F]{40}$ && $team =~ ^[A-Z0-9]{10}$ ]] || {
    echo 'Expected uppercase SHA-1 fingerprints and Apple Team ID.' >&2
    exit 2
}

cd "$(dirname "$0")/.."
export GOTOOLCHAIN=local GOWORK=off GOENV=off GOFLAGS=-mod=readonly
[[ $(go env GOVERSION) == go1.27.5 ]] || { echo 'Go 1.27.5 is required.' >&2; exit 1; }
goreleaser --version | awk '$1 == "GitVersion:" && $2 == "2.20.6" { found = 1 } END { exit !found }' || {
    echo 'GoReleaser 2.20.6 is required.' >&2
    exit 1
}
work=$(mktemp -d "${TMPDIR:-/tmp}/clisati-apple.XXXXXXXX")
echo "Work directory: $work" >&2
exec 3>&1 1>&2
printf 'dist: "%s/build"\n' "$work" > "$work/goreleaser.yaml"
cat .goreleaser.yaml >> "$work/goreleaser.yaml"
goreleaser check -f "$work/goreleaser.yaml"
goreleaser build --snapshot -f "$work/goreleaser.yaml"
revision=$(git rev-parse HEAD)
version=$(plutil -extract version raw -o - "$work/build/metadata.json")
[[ $version == "0.0.0-snapshot.$revision" || $version == "0.0.0-snapshot.$revision-dirty" ]]
printf '%s\n' "$version" > "$work/version"
for doc in LICENSE THIRD_PARTY_NOTICES.md README.md; do
    install -m 0644 "$doc" "$work/$doc"
done

sign_binary() {
    local binary=$1
    shift
    codesign --force --sign "$application_sha" --identifier io.github.benabot.clisati \
        --options runtime --timestamp "$binary"
    codesign --verify --strict --all-architectures --verbose=2 \
        -R="anchor apple generic and certificate leaf = H\"$application_sha\" and certificate leaf[subject.OU] = \"$team\"" "$binary"
    local cpu metadata
    for cpu in "$@"; do
        metadata=$(codesign --display --arch "$cpu" --verbose=4 "$binary" 2>&1)
        printf '%s\n' "$metadata"
        [[ $metadata == *'Authority=Developer ID Application:'* && $metadata == *'Authority=Developer ID Certification Authority'* &&
            $metadata == *'Authority=Apple Root CA'* && $metadata == *'Timestamp='* && $metadata == *'(runtime)'* ]]
        [[ -z $(codesign --display --arch "$cpu" --entitlements - "$binary") ]]
    done
}

mkdir -p "$work/signed/arm64" "$work/signed/amd64"
for arch in arm64 amd64; do
    case $arch in
        arm64) cpu=arm64; target=darwin_arm64_v8.0; feature=GOARM64=v8.0 ;;
        amd64) cpu=x86_64; target=darwin_amd64_v1; feature=GOAMD64=v1 ;;
    esac
    binary="$work/signed/$arch/clisati"
    install -m 0755 "$work/build/clisati_$target/clisati" "$binary"
    [[ $(lipo -archs "$binary") == "$cpu" ]]
    sign_binary "$binary" "$cpu"
    info=$(go version -m "$binary")
    printf '%s\n' "$info"
    for setting in 'go1.27.5' 'CGO_ENABLED=0' '-trimpath=true' 'GOOS=darwin' "GOARCH=$arch" "$feature" "vcs.revision=$revision"; do
        grep -Fq -- "$setting" <<< "$info"
    done
done

mkdir "$work/universal"
universal="$work/universal/clisati"
lipo -create "$work/signed/arm64/clisati" "$work/signed/amd64/clisati" -output "$universal"
archs=$(lipo -archs "$universal")
[[ $archs == 'arm64 x86_64' || $archs == 'x86_64 arm64' ]]
sign_binary "$universal" arm64 x86_64

scripts/apple-package.sh "$work" "$installer_sha" "$team"

cd "$work"
(cd signed && /usr/bin/zip -X "$work/submission.zip" arm64/clisati amd64/clisati)
for arch in arm64 amd64; do
    unzip -p submission.zip "$arch/clisati" | cmp - "signed/$arch/clisati"
done
shasum -a 256 submission.zip submission.pkg signed/{arm64,amd64}/clisati LICENSE THIRD_PARTY_NOTICES.md README.md > inputs.sha256
printf '%s\n' "$work" >&3
