#!/bin/bash
# Package the signed universal binary from a prepared snapshot workspace.
set -euo pipefail
export LC_ALL=C
umask 077

if [[ $# != 3 || $(uname -s) != Darwin ]]; then
    echo "Usage (macOS): $0 WORK_DIRECTORY INSTALLER_SHA1 TEAM_ID" >&2
    exit 2
fi
cd "$1"
installer_sha=$2
team=$3
[[ $installer_sha =~ ^[0-9A-F]{40}$ && $team =~ ^[A-Z0-9]{10}$ && ! -e submission.pkg ]]
installer_identity=$(security find-identity -v -p basic | awk -v sha="$installer_sha" '$2 == sha')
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
productsign --sign "$installer_sha" --timestamp "$build/unsigned.pkg" "$build/signed.pkg"
pkg_signature=$(pkgutil --check-signature "$build/signed.pkg")
printf '%s\n' "$pkg_signature"
[[ $pkg_signature == *'signed by a certificate trusted'* && $pkg_signature == *'Signed with a trusted timestamp'* &&
    $pkg_signature == *'1. Developer ID Installer:'*"($team)"* &&
    $pkg_signature == *'Developer ID Certification Authority'* && $pkg_signature == *'Apple Root CA'* ]]
# The XAR table contains public certificates only. Check the exact leaf used by productsign.
xar -f "$build/signed.pkg" --dump-toc="$build/xar-toc.xml"
leaf_sha=$(xmllint --xpath "string((//*[local-name()='X509Certificate'])[1])" "$build/xar-toc.xml" |
    base64 -D | shasum -a 1 | awk '{ print toupper($1) }')
[[ $leaf_sha == "$installer_sha" ]]

pkgutil --expand-full "$build/signed.pkg" "$build/inspection"
component="$build/inspection/component.pkg"
cmp "$universal" "$component/Payload/bin/clisati"
cmp LICENSE "$component/Payload/share/doc/clisati/LICENSE"
cmp THIRD_PARTY_NOTICES.md "$component/Payload/share/doc/clisati/THIRD_PARTY_NOTICES.md"
lsbom -p fmug "$component/Bom" | awk '
    $1 ~ /(^|\/)\._/ { next }
    { print; count++ }
    $3 != 0 || $4 != 0 { bad = 1 }
    $1 ~ /\/(LICENSE|THIRD_PARTY_NOTICES\.md)$/ { if ($2 != 100644) bad = 1; next }
    $1 == "./bin/clisati" { if ($2 != 100755) bad = 1; next }
    $1 !~ /^(\.|\.\/bin|\.\/share|\.\/share\/doc|\.\/share\/doc\/clisati)$/ || $2 != 40755 { bad = 1 }
    END { exit bad || count != 8 }
'
mv "$build/signed.pkg" submission.pkg
