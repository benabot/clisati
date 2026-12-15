#!/bin/bash
# Package the universal binary, optionally producing an unsigned lifecycle fixture.
set -euo pipefail
export LC_ALL=C
umask 077

if [[ ( $# != 3 && $# != 4 ) || $(uname -s) != Darwin ]]; then
    echo "Usage (macOS): $0 WORK_DIRECTORY INSTALLER_SHA1 TEAM_ID [KEYCHAIN]" >&2
    echo "       $0 --recipe WORK_DIRECTORY VERSION" >&2
    exit 2
fi
scripts=$(cd "$(dirname "$0")" && pwd)
recipe=false
if [[ $1 == --recipe ]]; then
    [[ $# == 3 ]]
    recipe=true
    cd "$2"
    label=$3
else
    cd "$1"
    label=$(<version)
    installer_sha=$2
    team=$3
    [[ $installer_sha =~ ^[0-9A-F]{40}$ && $team =~ ^[A-Z0-9]{10}$ && ! -e submission.pkg ]]
    if [[ -n ${4:-} ]]; then
        [[ -f $4 && $4 -ef signing.keychain-db ]]
        set -- "$4"
    else
        set --
    fi
fi

pkg_id=io.github.benabot.clisati
guarded=true
if [[ $label =~ ^0\.0\.0-snapshot\.[0-9a-f]{40}(-dirty)?$ ]]; then
    pkg_version=0.0.0
    guarded=$recipe
else
    pkg_version=$(/usr/bin/python3 -I -B "$scripts/../.github/scripts/release_guard.py" --installer-version "$label")
fi

build=$(mktemp -d ./package.XXXXXXXX)
payload="$build/payload"
universal=universal/clisati
archs=$(lipo -archs "$universal")
[[ $archs == 'arm64 x86_64' || $archs == 'x86_64 arm64' ]]
if ! $recipe; then
    installer_identity=$(security find-identity -v -p basic "$@" | awk -v sha="$installer_sha" '$2 == sha')
    [[ $installer_identity == *\"Developer\ ID\ Installer:*"($team)"\" ]] || {
        echo 'Expected Developer ID Installer identity was not found.' >&2
        exit 1
    }
    codesign --verify --strict --all-architectures --verbose=2 \
        -R="anchor apple generic and certificate leaf[subject.OU] = \"$team\" and certificate leaf[field.1.2.840.113635.100.6.1.13] exists" \
        "$universal"
fi
# Set every directory explicitly. Intermediate directories created under umask 077
# must not end up with mode 0700 in the Installer payload.
install -d -m 0755 "$payload" "$payload/bin" "$payload/share" "$payload/share/doc" "$payload/share/doc/clisati"
install -m 0755 "$universal" "$payload/bin/clisati"
install -m 0644 LICENSE THIRD_PARTY_NOTICES.md "$payload/share/doc/clisati/"

guard=()
if $guarded; then
    install -d -m 0755 "$build/scripts"
    install -m 0755 "$scripts/apple-preinstall.sh" "$build/scripts/preinstall"
    printf '%s\n' "$pkg_version" > "$build/scripts/version"
    chmod 0644 "$build/scripts/version"
    guard=(--scripts "$build/scripts")
fi
COPYFILE_DISABLE=1 pkgbuild --root "$payload" --install-location /usr/local --ownership recommended \
    --identifier "$pkg_id" --version "$pkg_version" ${guard[@]+"${guard[@]}"} "$build/component.pkg" >&2
plutil -create xml1 "$build/requirements.plist"
plutil -insert arch -json '["arm64", "x86_64"]' "$build/requirements.plist"
productbuild --synthesize --product "$build/requirements.plist" --package "$build/component.pkg" "$build/Distribution" >&2
if [[ $label == v* && $label != *-rc.* ]]; then
    /usr/bin/python3 -I -B - "$build/Distribution" <<'PY'
import sys
import xml.etree.ElementTree as ET

path = sys.argv[1]
tree = ET.parse(path, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True, insert_pis=True)))
root = tree.getroot()
if root.tag != "installer-gui-script" or root.findall("title"):
    sys.exit("Unexpected synthesized distribution")
title = ET.Element("title")
title.text = "Clisati"
root.insert(0, title)
tree.write(path, encoding="utf-8", xml_declaration=True)
PY
fi
productbuild --distribution "$build/Distribution" --package-path "$build" --identifier "$pkg_id" \
    --version "$pkg_version" "$build/unsigned.pkg" >&2
if $recipe; then
    printf '%s/%s\n' "$PWD" "${build#./}/unsigned.pkg"
    exit
fi
if [[ $# == 1 ]]; then
    set -- --keychain "$1"
fi
productsign "$@" --sign "$installer_sha" --timestamp "$build/unsigned.pkg" "$build/signed.pkg"
/bin/bash "$scripts/apple-verify.sh" package "$build/signed.pkg" "$installer_sha" "$team" "$build" "$pkg_version"
cmp "$universal" "$build/inspection/component.pkg/Payload/bin/clisati"
mv "$build/signed.pkg" submission.pkg
