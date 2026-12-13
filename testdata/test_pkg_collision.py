"""Check the preinstall extracted from an unsigned macOS recipe PKG."""

import argparse
from pathlib import Path
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preinstall", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        binary = root / "usr/local/bin/clisati"
        notice = root / "usr/local/share/doc/clisati/LICENSE"
        binary.parent.mkdir(parents=True)
        notice.parent.mkdir(parents=True)
        third_party = root / "foreign"
        third_party.write_text("synthetic\n")

        def check(error=None):
            result = subprocess.run(
                [args.preinstall.resolve(), "recipe.pkg", "/usr/local", root],
                capture_output=True, text=True, timeout=15,
            )
            if error is None:
                assert result.returncode == 0, result
            else:
                assert result.returncode == 1 and error in result.stderr, result
            assert third_party.read_text() == "synthetic\n"

        check()
        binary.write_bytes(third_party.read_bytes())
        check("Cannot replace unowned path")
        assert binary.read_bytes() == third_party.read_bytes()
        binary.unlink()
        for path, target in (
            (binary, third_party), (binary, root / "missing"), (notice, third_party),
        ):
            path.symlink_to(target)
            check("Cannot replace unowned path")
            assert path.readlink() == target
            path.unlink()
        binary.parent.rmdir()
        other_bin = root / "bin"
        other_bin.mkdir()
        binary.parent.symlink_to(other_bin)
        check("Conflicting directory")
        assert binary.parent.readlink() == other_bin
    print("OK empty prefix, foreign file, live and dangling symlinks, notice and directory collisions")


if __name__ == "__main__":
    main()
