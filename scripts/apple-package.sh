#!/bin/bash
# Package the signed universal binary from a prepared snapshot workspace.
set -euo pipefail
export LC_ALL=C
umask 077

if [[ ( $# != 3 && $# != 4 ) || $(uname -s) != Darwin ]]; then
    echo "Usage (macOS): $0 WORK_DIRECTORY INSTALLER_SHA1 TEAM_ID" >&2
    exit 2
fi
verify=$(cd "$(dirname "$0")" && pwd)/apple-verify.sh
cd "$1"
installer_sha=$2
team=$3
[[ $installer_sha =~ ^[0-9A-F]{40}$ && $team =~ ^[A-Z0-9]{10}$ && ! -e submission.pkg ]]
if [[ -n ${4:-} ]]; then
    [[ -f $4 && $4 -ef signing.keychain-db ]]
    set -- "$4"
else
    set --
fi
installer_identity=$(security find-identity -v -p basic "$@" | awk -v sha="$installer_sha" '$2 == sha')
[[ $installer_identity == *\"Developer\ ID\ Installer:*"($team)"\" ]] || {
    echo 'Expected Developer ID Installer identity was not found.' >&2
    exit 1
}

pkg_id=io.github.benabot.clisati
# The snapshot label stays in the CLI and filenames. Installer compares dotted numbers.
pkg_version=0.0.0
build=$(mktemp -d ./package.XXXXXXXX)
payload="$build/payload"
universal=universal/clisati
archs=$(lipo -archs "$universal")
[[ $archs == 'arm64 x86_64' || $archs == 'x86_64 arm64' ]]
codesign --verify --strict --all-architectures --verbose=2 \
    -R="anchor apple generic and certificate leaf[subject.OU] = \"$team\" and certificate leaf[field.1.2.840.113635.100.6.1.13] exists" \
    "$universal"
# Set every directory explicitly. Intermediate directories created under umask 077
# must not end up with mode 0700 in the Installer payload.
install -d -m 0755 "$payload" "$payload/bin" "$payload/share" "$payload/share/doc" "$payload/share/doc/clisati"
install -m 0755 "$universal" "$payload/bin/clisati"
install -m 0644 LICENSE THIRD_PARTY_NOTICES.md "$payload/share/doc/clisati/"

COPYFILE_DISABLE=1 pkgbuild --root "$payload" --install-location /usr/local --ownership recommended \
    --identifier "$pkg_id" --version "$pkg_version" "$build/component.pkg"
plutil -create xml1 "$build/requirements.plist"
plutil -insert arch -json '["arm64", "x86_64"]' "$build/requirements.plist"
productbuild --synthesize --product "$build/requirements.plist" --package "$build/component.pkg" "$build/Distribution"
productbuild --distribution "$build/Distribution" --package-path "$build" --identifier "$pkg_id" \
    --version "$pkg_version" "$build/unsigned.pkg"
if [[ $# == 1 ]]; then
    set -- --keychain "$1"
fi
productsign "$@" --sign "$installer_sha" --timestamp "$build/unsigned.pkg" "$build/signed.pkg"
/bin/bash "$verify" package "$build/signed.pkg" "$installer_sha" "$team" "$build"
cmp "$universal" "$build/inspection/component.pkg/Payload/bin/clisati"
mv "$build/signed.pkg" submission.pkg
