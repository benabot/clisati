"""Exercise the PKG guard on macOS without changing any system path."""

import argparse
import os
from pathlib import Path
import stat
import subprocess
import tempfile


def snapshot(root):
    contents = {}
    for path in (root, *root.rglob("*")):
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode):
            payload = path.readlink()
        elif stat.S_ISREG(info.st_mode):
            payload = path.read_bytes()
        else:
            payload = None
        acl_listing = subprocess.check_output(["/bin/ls", "-ldebn", path])
        contents[path] = (info.st_mode, info.st_uid, info.st_gid, acl_listing, payload)
    return contents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preinstall", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        root = Path(work).resolve()
        preinstall = args.preinstall.resolve()
        binary = root / "usr/local/bin/clisati"
        notice = root / "usr/local/share/doc/clisati/LICENSE"
        binary.parent.mkdir(parents=True)
        notice.parent.mkdir(parents=True)
        third_party = root / "foreign"
        third_party.write_text("synthetic\n")

        def check(arguments, error=None):
            before = snapshot(root)
            result = subprocess.run(
                arguments, capture_output=True, text=True, timeout=15,
                env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"},
            )
            if error is None:
                assert result.returncode == 0, result
            else:
                assert result.returncode == 1 and error in result.stderr, result
            assert before == snapshot(root), "guard changed the fixture"

        def check_function(*arguments, error=None):
            check(["/bin/bash", "-c", 'source "$1"; shift; "$@"', "fixture", preinstall, *arguments], error)

        prefix = binary.parent.parent
        prefix.chmod(0o755)
        if os.geteuid() != 0:
            check(["/bin/bash", preinstall, "recipe.pkg", "/usr/local", root], "Path is not owned by root")
            check_function("check_directory", prefix, error=f"Path is not owned by root: {prefix}")
        check_function("check_volume_path", "/")
        for mode in (0o775, 0o757):
            prefix.chmod(mode)
            check_function("check_directory", prefix, error=f"Path is writable by group or others: {prefix}")
        prefix.chmod(0o755)
        subprocess.run(["/bin/chmod", "+a", "everyone allow add_file,add_subdirectory,delete_child", prefix], check=True)
        # With an xattr, macOS prints @ even though the ACL is still present.
        subprocess.run(["/usr/bin/xattr", "-w", "com.clisati.fixture", "synthetic", prefix], check=True)
        check_function("check_directory", prefix, error=f"ACL on privileged path: {prefix}")
        subprocess.run(["/bin/chmod", "-N", prefix], check=True)

        check_function("receipt_directory", "", "/")
        var = root / "var"
        var.symlink_to("private/var\n")
        check_function("receipt_directory", root, root, error=f"Unexpected receipt directory alias: {var}")
        var.unlink()
        var.symlink_to(binary.parent)
        check_function("receipt_directory", root, root, error=f"Unexpected receipt directory alias: {var}")
        var.unlink()

        receipt = root / "receipt.bom"
        receipt.symlink_to(third_party)
        check_function("check_receipt_file", receipt, error=f"Conflicting receipt file: {receipt}")
        receipt.unlink()
        receipt.write_text("synthetic\n")
        receipt.chmod(0o666)
        check_function("check_receipt_file", receipt, error=f"Path is writable by group or others: {receipt}")

        check_function("check_payload", prefix, "")
        binary.write_bytes(third_party.read_bytes())
        check_function("check_payload", prefix, "", error="Cannot replace unowned path")
        assert binary.read_bytes() == third_party.read_bytes()
        binary.unlink()
        for path, target in (
            (binary, third_party), (binary, root / "missing"), (notice, third_party),
        ):
            path.symlink_to(target)
            check_function("check_payload", prefix, "", error="Cannot replace unowned path")
            assert path.readlink() == target
            path.unlink()
        binary.parent.rmdir()
        other_bin = root / "bin"
        other_bin.mkdir()
        binary.parent.symlink_to(other_bin)
        check_function("check_directory", binary.parent, error="Conflicting directory")
        assert binary.parent.readlink() == other_bin
    print("OK untrusted owner, Unix modes, ACL with xattr, redirected directory and untrusted receipt file")
    print("OK preserved fixture paths, modes, ACLs and contents on refusal")


if __name__ == "__main__":
    main()
