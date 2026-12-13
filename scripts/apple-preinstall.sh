#!/bin/bash
# Runs as preinstall for the guarded PKG. Installer passes the target volume as $3.
set -euo pipefail
export LC_ALL=C

refuse() {
    printf 'Clisati Installer: %s\n' "$*" >&2
    exit 1
}

target_device=
checked_device=
checked_mount=

check_metadata() {
    local path=$1 kind=$2 metadata listing owner group mode links device
    metadata=$(/usr/bin/stat -f '%u:%g:%OLp:%l:%d' "$path") || refuse "Cannot inspect metadata: $path"
    [[ $metadata =~ ^([0-9]+):([0-9]+):([0-7]{1,4}):([0-9]+):([0-9]+)$ ]] ||
        refuse "Invalid metadata: $path"
    owner=${BASH_REMATCH[1]} group=${BASH_REMATCH[2]} mode=${BASH_REMATCH[3]}
    links=${BASH_REMATCH[4]} device=${BASH_REMATCH[5]}
    (( (8#$mode & 0022) == 0 )) || refuse "Path is writable by group or others: $path"
    # -e lists ACL entries even when xattrs take precedence over the + marker.
    # -b escapes newlines in filenames, leaving actual ACL entries on separate lines.
    listing=$(/bin/ls -ldebn "$path") || refuse "Cannot inspect ACL: $path"
    [[ ${listing:10:1} != + && $listing != *$'\n'* ]] || refuse "ACL on privileged path: $path"
    [[ $owner == 0 ]] || refuse "Path is not owned by root: $path"
    [[ -z $target_device || $device == "$target_device" ]] || refuse "Path crosses a mounted filesystem: $path"
    [[ $kind == directory || $links == 1 ]] || refuse "Unexpected link count: $path"
    [[ $kind != payload || $group == 0 ]] || refuse "Payload is not owned by root:wheel: $path"
}

check_directory() {
    local path=$1
    [[ ! -L $path ]] || refuse "Conflicting directory: $path"
    [[ -e $path || ${2:-} != optional ]] || return 0
    [[ -d $path ]] || refuse "Conflicting directory: $path"
    check_metadata "$path" directory
}

check_mount() {
    local path=$1 info mount_point owners
    info=$(/usr/sbin/diskutil info -plist "$path") || refuse "Cannot inspect target volume: $path"
    mount_point=$(/usr/bin/plutil -extract MountPoint raw -o - - <<< "$info") ||
        refuse "Cannot identify target mount point: $path"
    owners=$(/usr/bin/plutil -extract GlobalPermissionsEnabled raw -o - - <<< "$info") ||
        refuse "Cannot establish ownership enforcement: $path"
    [[ $mount_point == "$path" && $owners == true ]] || refuse "Mount lacks ownership enforcement: $path"
}

check_volume_path() {
    local path=$1 parent device
    if [[ $path != / ]]; then
        parent=${path%/*}
        check_volume_path "${parent:-/}"
    fi
    check_directory "$path"
    device=$(/usr/bin/stat -f '%d' "$path") || refuse "Cannot identify filesystem: $path"
    if [[ $device != "$checked_device" ]]; then
        check_mount "$path"
        checked_device=$device
        checked_mount=$path
    fi
}

receipt_directory() {
    local root=$1 volume=$2 path="$1/var" link
    if [[ -L $path ]]; then
        # macOS normally links /var to private/var. Inspect the canonical tree
        # and keep that exact alias inside the selected volume.
        # Preserve a trailing newline in the link target during command substitution.
        link=$(/usr/bin/readlink -n "$path" && printf .) || refuse "Cannot inspect receipt path: $path"
        link=${link%.}
        [[ $link == private/var || ( $volume == / && $link == /private/var ) ]] ||
            refuse "Unexpected receipt directory alias: $path"
        [[ $(/usr/bin/stat -f '%u' "$path") == 0 ]] || refuse "Receipt alias is not owned by root: $path"
        check_directory "$root/private"
        path="$root/private/var"
        check_directory "$path"
    else
        check_directory "$path" optional
    fi
    check_directory "$path/db" optional
    check_directory "$path/db/receipts" optional
    printf '%s\n' "$path/db/receipts"
}

check_receipt_file() {
    local path=$1
    [[ -L $path || -e $path ]] || return 0
    [[ ! -L $path && -f $path ]] || refuse "Conflicting receipt file: $path"
    check_metadata "$path" receipt
}

check_payload() {
    local prefix=$1 receipt_bom=$2 relative item expected crc size
    for relative in bin/clisati share/doc/clisati/LICENSE share/doc/clisati/THIRD_PARTY_NOTICES.md; do
        item="$prefix/$relative"
        [[ -L $item || -e $item ]] || continue
        [[ ! -L $item && -f $item && -n $receipt_bom ]] || refuse "Cannot replace unowned path: $item"
        check_metadata "$item" payload
        expected=$(/usr/bin/lsbom -f -p fsc "$receipt_bom" |
            /usr/bin/awk -F '\t' -v path="./$relative" '$1 == path { print $3, $2 }')
        read -r crc size _ < <(/usr/bin/cksum "$item")
        [[ $expected == "$crc $size" ]] || refuse "File differs from the installed receipt: $item"
    done
}

main() {
    local volume=${3:-} root prefix pkg_id version_pattern incoming incoming_key directory
    local receipt_dir receipt_plist bom receipt_bom receipt installed installed_key location
    [[ $volume == /* ]] || refuse 'Missing target volume.'
    if [[ $volume != / ]]; then
        volume=${volume%/}
        case "$volume/" in
            *//*|*/./*|*/../*) refuse 'Invalid target volume path.' ;;
        esac
    fi
    check_volume_path "$volume"
    [[ $checked_mount == "$volume" ]] || refuse "Target is not a mount point: $volume"
    target_device=$checked_device
    root=${volume%/}
    prefix="$root/usr/local"
    pkg_id=io.github.benabot.clisati
    version_pattern='^(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,8})$'
    incoming=$(<"${0%/*}/version")
    [[ $incoming =~ $version_pattern ]] || refuse 'Invalid package version.'
    incoming_key=$(printf '%06d%06d%09d' "${BASH_REMATCH[@]:1}")

    for directory in "$root/usr" "$prefix" "$prefix/bin" "$prefix/share" "$prefix/share/doc" "$prefix/share/doc/clisati"; do
        check_directory "$directory" optional
    done

    receipt_dir=$(receipt_directory "$root" "$volume") || exit 1
    receipt_plist="$receipt_dir/$pkg_id.plist"
    bom="$receipt_dir/$pkg_id.bom"
    check_receipt_file "$receipt_plist"
    check_receipt_file "$bom"

    receipt_bom=
    if receipt=$(/usr/sbin/pkgutil --volume "$volume" --pkg-info-plist "$pkg_id" 2>/dev/null); then
        [[ -f $receipt_plist && -f $bom ]] || refuse 'Receipt files are missing from the trusted receipt directory.'
        installed=$(/usr/bin/plutil -extract pkg-version raw -o - - <<< "$receipt")
        [[ $installed =~ $version_pattern ]] || refuse 'Unrecognized installed version.'
        installed_key=$(printf '%06d%06d%09d' "${BASH_REMATCH[@]:1}")
        [[ $incoming_key < $installed_key ]] && refuse "Downgrade $installed to $incoming. Remove the installed PKG first."
        location=$(/usr/bin/plutil -extract install-location raw -o - - <<< "$receipt")
        [[ ${location#/} == usr/local ]] || refuse 'Unexpected receipt install location.'
        receipt_bom=$bom
    elif [[ -e $receipt_plist || -e $bom ]]; then
        refuse 'Cannot verify the installed receipt.'
    fi

    check_payload "$prefix" "$receipt_bom"
}

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
    main "$@"
fi
