#!/bin/bash
# Shared by the local signer and both native qualification jobs.
set -euo pipefail
export LC_ALL=C
umask 077

verify_binary() {
    local binary=$1 application_sha=$2 team=$3 archs entitlements
    shift 3
    archs=$(lipo -archs "$binary")
    if [[ $# == 2 ]]; then
        [[ $archs == 'arm64 x86_64' || $archs == 'x86_64 arm64' ]]
    else
        [[ $# == 1 && $archs == "$1" ]]
    fi
    codesign --verify --strict --all-architectures --verbose=2 \
        -R="anchor apple generic and certificate 1[subject.OU] = \"G2\" and certificate leaf = H\"$application_sha\" and certificate leaf[subject.OU] = \"$team\"" "$binary"
    local cpu metadata
    for cpu in "$@"; do
        metadata=$(codesign --display --arch "$cpu" --verbose=4 "$binary" 2>&1)
        printf '%s\n' "$metadata"
        [[ $metadata == *'Authority=Developer ID Application:'* && $metadata == *'Authority=Developer ID Certification Authority'* &&
            $metadata == *'Authority=Apple Root CA'* && $metadata == *'Timestamp='* && $metadata == *'(runtime)'* ]]
        [[ $metadata == *"TeamIdentifier=$team"* ]]
        entitlements=$(codesign --display --arch "$cpu" --entitlements - "$binary")
        [[ -z $entitlements ]]
    done
}

if [[ $1 == binary ]]; then
    shift
    verify_binary "$@"
    exit
fi
[[ $1 == package && ( $# == 5 || $# == 6 ) ]]
package=$2
installer_sha=$3
team=$4
build=$5
version=${6:-0.0.0}
pkg_signature=$(pkgutil --check-signature "$package")
printf '%s\n' "$pkg_signature"
[[ $pkg_signature == *'signed by a certificate trusted'* && $pkg_signature == *'Signed with a trusted timestamp'* &&
    $pkg_signature == *'1. Developer ID Installer:'*"($team)"* &&
    $pkg_signature == *'Developer ID Certification Authority'* && $pkg_signature == *'Apple Root CA'* ]]
# The XAR table contains public certificates only. Check the exact leaf used by productsign.
xar -f "$package" --dump-toc="$build/xar-toc.xml"
leaf_sha=$(xmllint --xpath "string((//*[local-name()='X509Certificate'])[1])" "$build/xar-toc.xml" |
    base64 -D | shasum -a 1 | awk '{ print toupper($1) }')
[[ $leaf_sha == "$installer_sha" ]]
issuer_sha=$(xmllint --xpath "string((//*[local-name()='X509Certificate'])[2])" "$build/xar-toc.xml" |
    base64 -D | shasum -a 256 | awk '{ print $1 }')
[[ $issuer_sha == f16cd3c54c7f83cea4bf1a3e6a0819c8aaa8e4a1528fd144715f350643d2df3a ]]

pkgutil --expand-full "$package" "$build/inspection"
component="$build/inspection/component.pkg"
lsbom -p fmugsc "$component/Bom" | /usr/bin/python3 -I -B "$(dirname "$0")/apple-payload.py" "$build/inspection" "$version"
cmp LICENSE "$component/Payload/share/doc/clisati/LICENSE"
cmp THIRD_PARTY_NOTICES.md "$component/Payload/share/doc/clisati/THIRD_PARTY_NOTICES.md"
