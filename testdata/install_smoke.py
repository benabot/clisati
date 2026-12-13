"""Exercise an installed Clisati with synthetic data (run in a network sandbox)."""

import argparse
import os
from pathlib import Path
import sys
import tempfile

from tui_render_pty import session

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
from qualify import run, smoke


def verify_home(binary, root):
    env = {"HOME": str(root), "PATH": "", "TERM": "dumb", "NO_COLOR": "1"}
    run([binary, "train"], env=env, input=b"pwd\n")
    run([binary, "prefs", "--language", "fr"], env=env)
    data = root / ".local" / "share"
    saved = data / "clisati"
    original = {file.name: file.read_bytes() for file in saved.iterdir()}
    assert set(original) == {"progress.json", "preferences.json"}
    legacy = data / "cli-drill"
    # Simulate the layout left by the former command in this temporary HOME.
    saved.rename(legacy)
    assert "Premiers pas Unix" in run([binary, "chapters"], env=env)
    assert "Exercices acquis : 1" in run([binary, "stats"], env=env)
    assert not saved.exists()
    assert {file.name: file.read_bytes() for file in legacy.iterdir()} == original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=lambda path: Path(os.path.abspath(path)))
    parser.add_argument("version")
    parser.add_argument("sha")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        smoke(args.binary, args.version, args.sha, Path(work))
    with tempfile.TemporaryDirectory() as work:
        verify_home(args.binary, Path(work))
    with session(str(args.binary), "en", "mono", False) as capture:
        capture.expect("Start training")
        capture.send(b"\r")
        capture.expect("Print the current working")
        capture.send(b"pwd\r")
        capture.expect("Correct.")
        capture.assert_score(1, 1)
        capture.send(b"\x03")
        assert capture.finish() == 0
    print("OK isolated HOME and legacy data, TUI first answer and terminal restoration")


if __name__ == "__main__":
    main()
