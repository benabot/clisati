#!/bin/bash
# Runs as preinstall for the guarded PKG. Installer passes the target volume as $3.
set -euo pipefail
export LC_ALL=C

refuse() {
    printf 'Clisati Installer: %s\n' "$*" >&2
    exit 1
}

volume=${3:-}
[[ $volume == /* && -d $volume ]] || refuse 'Missing target volume.'
volume=$(cd "$volume" && /bin/pwd -P)
root=${volume%/}
prefix="$root/usr/local"
pkg_id=io.github.benabot.clisati
version_pattern='^(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,8})$'
incoming=$(<"${0%/*}/version")
[[ $incoming =~ $version_pattern ]] || refuse 'Invalid package version.'
incoming_key=$(printf '%06d%06d%09d' "${BASH_REMATCH[@]:1}")

for directory in "$root/usr" "$prefix" "$prefix/bin" "$prefix/share" "$prefix/share/doc" "$prefix/share/doc/clisati"; do
    [[ ! -L $directory && ( ! -e $directory || -d $directory ) ]] || refuse "Conflicting directory: $directory"
done

receipt_bom=
if receipt=$(/usr/sbin/pkgutil --volume "$volume" --pkg-info-plist "$pkg_id" 2>/dev/null); then
    installed=$(/usr/bin/plutil -extract pkg-version raw -o - - <<< "$receipt")
    [[ $installed =~ $version_pattern ]] || refuse 'Unrecognized installed version.'
    installed_key=$(printf '%06d%06d%09d' "${BASH_REMATCH[@]:1}")
    [[ $incoming_key < $installed_key ]] && refuse "Downgrade $installed to $incoming. Remove the installed PKG first."
    location=$(/usr/bin/plutil -extract install-location raw -o - - <<< "$receipt")
    [[ ${location#/} == usr/local ]] || refuse 'Unexpected receipt install location.'
    receipt_bom="$root/var/db/receipts/$pkg_id.bom"
fi

for relative in bin/clisati share/doc/clisati/LICENSE share/doc/clisati/THIRD_PARTY_NOTICES.md; do
    item="$prefix/$relative"
    [[ -L $item || -e $item ]] || continue
    [[ ! -L $item && -f $item && -n $receipt_bom && ! -L $receipt_bom && -f $receipt_bom ]] ||
        refuse "Cannot replace unowned path: $item"
    [[ $(/usr/bin/stat -f '%u:%g:%l' "$item") == 0:0:1 ]] || refuse "Unexpected owner or link count: $item"
    expected=$(/usr/bin/lsbom -f -p fsc "$receipt_bom" |
        /usr/bin/awk -F '\t' -v path="./$relative" '$1 == path { print $3, $2 }')
    read -r crc size _ < <(/usr/bin/cksum "$item")
    [[ $expected == "$crc $size" ]] || refuse "File differs from the installed receipt: $item"
done
