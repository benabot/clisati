"""Exercise an installed Clisati with synthetic data (run in a network sandbox)."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from tui_render_pty import session

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
from qualify import check_network_isolation, fixture, network_sandbox, run, smoke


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


def check_no_external_command(binary, root):
    _, env = fixture(root)
    witness = root / "would-have-run"
    touch = shutil.which("touch")
    strace = shutil.which("strace")
    assert touch and strace
    trace = root / "exec.trace"
    answer = f"pwd; {touch} {witness.name}\n"
    output = run([strace, "-f", "-qq", "-e", "trace=execve,execveat", "-o", trace, binary, "train"],
                 env=env, cwd=root, input=answer.encode())
    assert "Correct answers: 0/1" in output and not witness.exists()
    assert len(re.findall(r"\bexecve(?:at)?\(", trace.read_text())) == 1, trace.read_text()
    print("OK incorrect answer: no marker and only Clisati in the execve trace", flush=True)


def check_macos_no_external_command(binary, root):
    _, env = fixture(root)
    witness = root / "would-have-run"
    touch = "/usr/bin/touch"
    # A positive control proves that the network sandbox and empty PATH do not stop
    # the absolute command from creating the same marker in this directory.
    run([touch, witness.name], env=env, cwd=root)
    assert witness.is_file()
    witness.unlink()
    for answer in (f"{touch} {witness.name}", f"pwd; {touch} {witness.name}"):
        output = run([binary, "train"], env=env, cwd=root, input=f"{answer}\n".encode())
        assert "Correct answers: 0/1" in output and not witness.exists()
    print("OK incorrect answers: direct and compound commands did not create the marker", flush=True)


def installed_smoke(binary, version, sha):
    with tempfile.TemporaryDirectory() as work:
        smoke(binary, version, sha, Path(work))
    with tempfile.TemporaryDirectory() as work:
        verify_home(binary, Path(work))
    with session(str(binary), "en", "mono", False) as capture:
        capture.expect("Start training")
        capture.send(b"\r")
        capture.expect("Print the current working")
        capture.send(b"pwd\r")
        capture.expect("Correct.")
        capture.assert_score(1, 1)
        capture.send(b"\x03")
        assert capture.finish() == 0
    print("OK isolated HOME and legacy data, TUI first answer and terminal restoration", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=lambda path: Path(os.path.abspath(path)))
    parser.add_argument("version")
    parser.add_argument("sha")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--linux-offline", action="store_true", help="run in a verified Linux network sandbox")
    modes.add_argument("--macos-offline", action="store_true", help="run in a verified macOS network sandbox")
    modes.add_argument("--network-witness", nargs=2, metavar=("ADDRESSES", "NAMESPACE"), help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.linux_offline or args.macos_offline:
        expected = "linux" if args.linux_offline else "darwin"
        if sys.platform != expected or os.getuid() == 0 or os.geteuid() == 0:
            parser.error(f"offline mode requires {expected} and a non-root runner")
        with network_sandbox() as (wrapper, addresses, namespace):
            subprocess.run([*wrapper, sys.executable, "-B", __file__, args.binary, args.version, args.sha,
                            "--network-witness", addresses, namespace], check=True, timeout=90)
        return
    if args.network_witness:
        addresses, namespace = args.network_witness
        assert os.getuid() != 0 and os.geteuid() != 0
        check_network_isolation(json.loads(addresses), namespace)
        with tempfile.TemporaryDirectory() as work:
            witness = check_macos_no_external_command if sys.platform == "darwin" else check_no_external_command
            witness(args.binary, Path(work))
    installed_smoke(args.binary, args.version, args.sha)


if __name__ == "__main__":
    main()
