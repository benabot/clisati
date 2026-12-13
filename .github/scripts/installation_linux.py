"""Exercise the installed Linux AMD64 channels against the verified Snapshot."""

import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from urllib.request import urlopen

from installation_reference import ARCHIVE, SOURCE_SHA, TARGET, VERSION, digest
from qualify import fixture, run, verify_native
from snapshot import FILES, ROOT, build_settings, require


PREFIX = Path("/home/linuxbrew/.linuxbrew")
CASK_NAME = "clisati-test"
TAP = f"benabot/{CASK_NAME}"
CASK = f"{TAP}/{CASK_NAME}"
MODULE = "github.com/benabot/clisati"
PACKAGE = f"{MODULE}/cmd/clisati"
PSEUDO_VERSION = "v0.0.0-20261213165944-1fa05f11b065"
TRUST_REFUSAL = r"untrusted|not trusted|requires? explicit trust"
CASK_CHECKSUM_LABEL = rf"Cask {re.escape(CASK_NAME)} \([^\r\n]+\) reports different checksum"
CHECKSUM_REFUSAL = (
    rf"(?m)^[ \t]*(?:Error: )?(?:{CASK_CHECKSUM_LABEL}:|(?:SHA-?256|checksum) mismatch[!:]?[ \t]*$)"
)


@contextmanager
def scenario(label):
    print(f"RUN {label}", flush=True)
    try:
        yield
    except Exception:
        print(f"FAIL {label}", flush=True)
        raise
    print(f"PASS {label}", flush=True)


def command(args, env, *, reject=None, log=True, timeout=180):
    result = subprocess.run(args, env=env, text=True, capture_output=True, timeout=timeout)
    if log or result.returncode:
        print(result.stdout, end="", flush=True)
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr, flush=True)
    if reject is not None:
        diagnostic = f"{result.stdout}\n{result.stderr}"
        require(result.returncode > 0 and re.search(reject, diagnostic, re.IGNORECASE),
                f"expected refusal ({reject}) from {args[0]}")
        return diagnostic
    result.check_returncode()
    return result.stdout.strip()


def check_checksum_diagnostic(diagnostic, expected, actual):
    # Homebrew's download queue puts the recipe digest on the Cask error line.
    for role, label, digest_value in (
        ("expected", rf"(?:{CASK_CHECKSUM_LABEL}|Expected)", expected),
        ("downloaded", r"(?:SHA-256 checksum of downloaded file|Actual)", actual),
    ):
        values = re.findall(rf"^[ \t]*(?:Error: )?{label}:([^\r\n]*)", diagnostic, re.IGNORECASE | re.MULTILINE)
        for value in values:
            require(value.strip().lower() == digest_value, f"Homebrew reported the wrong {role} SHA-256")


def tool_env(root):
    root.mkdir()
    _, env = fixture(root)
    return env | {"PATH": os.getenv("PATH", os.defpath), "LC_ALL": "C.UTF-8"}


def qualify_go(root, go_version):
    bindir = root / "go-bin"
    bindir.mkdir()
    env = tool_env(root / "go-home") | {
        "GOBIN": str(bindir), "GOMODCACHE": str(root / "go-modules"), "GOCACHE": str(root / "go-cache"),
        "GOENV": "off", "GOTOOLCHAIN": "local", "GOWORK": "off",
        "GOPROXY": "https://proxy.golang.org", "GOSUMDB": "sum.golang.org",
    }
    require(command(["go", "version"], env) == f"go version go{go_version} linux/amd64", "unexpected Go toolchain")
    resolved = json.loads(command(["go", "list", "-m", "-json", f"{MODULE}@{SOURCE_SHA}"], env))
    require(resolved["Path"] == MODULE and resolved["Version"] == PSEUDO_VERSION
            and resolved["Origin"]["Hash"] == SOURCE_SHA, "unexpected Go module resolution")
    command(["go", "install", f"{PACKAGE}@{SOURCE_SHA}"], env, timeout=420)
    binary = bindir / "clisati"
    print(f"GOBIN: {bindir}; executable SHA-256: {digest(binary)}", flush=True)
    header = command(["readelf", "-h", binary], env)
    for field in (r"Class:\s+ELF64", r"Data:.*little endian", r"Machine:.*X86-64"):
        require(re.search(field, header, re.IGNORECASE), f"unexpected Go executable: missing {field}")
    command(["go", "version", "-m", binary], env)
    meta = json.loads(command(["go", "version", "-m", "-json", binary], env, log=False))
    module = meta["Main"]
    require(meta["Path"] == PACKAGE and meta["GoVersion"] == f"go{go_version}"
            and module["Path"] == MODULE and module["Version"] == PSEUDO_VERSION
            and re.fullmatch(r"h1:[A-Za-z0-9+/]{43}=", module["Sum"]) and "Replace" not in module,
            "unexpected Go binary module metadata")
    settings = build_settings(meta)
    require(settings.get("GOOS") == "linux" and settings.get("GOARCH") == "amd64", "unexpected Go build target")
    sha = settings.get("vcs.revision", "unknown")
    require(sha in {"unknown", SOURCE_SHA}, "Go binary reports another Git revision")
    return binary, sha


def offline(binary, version, sha):
    subprocess.run([sys.executable, "-B", ROOT / "testdata" / "install_smoke.py", binary, version, sha, "--linux-offline"],
                   check=True, timeout=110,
                   env={"PATH": os.getenv("PATH", os.defpath), "LANG": "C.UTF-8"})


def verify_docs(version):
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Homebrew image version has no matching published tag")
    for name in ("Tap-Trust.md", "Manpage.md", "Cask-Cookbook.md"):
        url = f"https://raw.githubusercontent.com/Homebrew/brew/{version}/docs/{name}"
        with urlopen(url, timeout=30) as document:
            require(document.read(1), f"empty Homebrew documentation: {url}")
        print(f"Versioned Homebrew documentation: https://github.com/Homebrew/brew/blob/{version}/docs/{name}", flush=True)


def json_files(directory):
    return {path.name: path.read_bytes() for path in directory.iterdir()}


def fingerprint(path):
    if path.is_symlink():
        return "link", os.readlink(path)
    return "file", digest(path), path.stat().st_mode


@contextmanager
def obstacle(destination, source, kind):
    require(not os.path.lexists(destination), f"collision fixture path is occupied: {destination}")
    if kind == "link":
        destination.symlink_to(source)
    else:
        shutil.copy2(source, destination)
    original = fingerprint(destination)
    try:
        yield
    finally:
        require(os.path.lexists(destination) and fingerprint(destination) == original,
                f"Homebrew altered the collision fixture: {destination}")
        destination.unlink()


def qualify_homebrew(work, root, go_binary, go_sha, data, data_env):
    env = tool_env(root / "brew-home") | {
        "XDG_CONFIG_HOME": str(root / "brew-config"), "HOMEBREW_CACHE": str(root / "brew-cache"),
        "HOMEBREW_NO_AUTO_UPDATE": "1", "HOMEBREW_NO_ANALYTICS": "1", "HOMEBREW_NO_SUDO": "1",
        "HOMEBREW_NO_COLOR": "1", "HOMEBREW_NO_INSTALL_CLEANUP": "1",
    }

    def brew(*args, **kwargs):
        return command([PREFIX / "bin" / "brew", *args], env, **kwargs)

    with scenario("runner Homebrew version, prefix and matching official documentation"):
        version_line = brew("--version").splitlines()[0]
        verify_docs(version_line.removeprefix("Homebrew "))
        require(Path(brew("--prefix")) == PREFIX, "Homebrew prefix differs from the Linux standard")
        tap = Path(brew("--repository")) / "Library" / "Taps" / "benabot" / f"homebrew-{CASK_NAME}"
        caskroom = Path(brew("--caskroom")) / CASK_NAME
        link = PREFIX / "bin" / "clisati"
        require(caskroom == PREFIX / "Caskroom" / CASK_NAME and os.access(link.parent, os.W_OK),
                "Homebrew runner Caskroom or prefix permissions differ")
        require(all(not os.path.lexists(path) for path in (tap, caskroom, link)),
                "Homebrew qualification requires an unused Cask, tap and binary path")

    snapshot = work / "archives" / ARCHIVE
    archive_hash = digest(snapshot)
    with tarfile.open(snapshot, "r:gz") as archive:
        expected = {name: hashlib.sha256(archive.extractfile(name).read()).hexdigest() for name in FILES}

    third_party = root / "third-party"
    third_party.write_text("Third-party fixture\n")
    stable_paths = (go_binary, third_party)
    stable_files = {path: fingerprint(path) for path in stable_paths}
    original_data = json_files(data)

    def preserved():
        require(json_files(data) == original_data, "shared synthetic progress/preferences changed")
        require({path: fingerprint(path) for path in stable_paths} == stable_files, "third-party or Go file changed")

    def read_shared(binary):
        require("Exercices acquis : 1" in run([binary, "stats"], env=data_env), "shared progress is unreadable")
        require("Premiers pas Unix" in run([binary, "chapters"], env=data_env), "shared French preference is unreadable")
        preserved()

    def installed(revision):
        staged = caskroom / f"{VERSION},{revision}"
        require(link.is_symlink() and link.resolve(strict=True) == (staged / "clisati").resolve(strict=True),
                "Homebrew link selects the wrong staging path")
        require({name: digest(staged / name) for name in FILES} == expected,
                "installed binary or licensing documents differ from the attested archive")
        output = run([link, "--version"], env=data_env)
        require(output.strip() == f"clisati version {VERSION} (SHA {SOURCE_SHA})", "unexpected Homebrew version/SHA")
        print(f"{link} -> {link.resolve()}; {output.strip()}; binary SHA-256: {expected['clisati']}", flush=True)
        read_shared(link)

    def removed():
        require(not os.path.lexists(link) and not os.path.lexists(caskroom), "Cask or link survived uninstall")
        preserved()

    tap.mkdir(parents=True)
    trusted = False
    try:
        casks = tap / "Casks"
        casks.mkdir()
        recipe = casks / f"{CASK_NAME}.rb"
        first = (work / f"{CASK_NAME}-1.rb").read_text()
        second = (work / f"{CASK_NAME}-2.rb").read_text()
        with scenario("Homebrew refuses an untrusted Cask"):
            recipe.write_text(first)
            brew("fetch", "--cask", "--verbose", CASK, reject=TRUST_REFUSAL)
        with scenario("targeted trust and incorrect checksum refusal"):
            trusted = True
            brew("trust", "--cask", CASK)
            trust = brew("trust")
            require(CASK in trust and TAP not in trust.split(), "trust is missing or broader than the test Cask")
            require(first.count(archive_hash) == 1, "verified checksum missing from the recipe")
            wrong_hash = ("0" if archive_hash[0] != "0" else "1") + archive_hash[1:]
            recipe.write_text(first.replace(archive_hash, wrong_hash))
            diagnostic = brew("fetch", "--cask", "--verbose", CASK, reject=CHECKSUM_REFUSAL)
            check_checksum_diagnostic(diagnostic, wrong_hash, archive_hash)
        with scenario("select and fetch the Linux AMD64 archive"):
            recipe.write_text(first)
            brew("fetch", "--cask", "--verbose", CASK)
            downloaded = Path(brew("--cache", "--cask", CASK))
            require(downloaded.name.endswith(ARCHIVE) and digest(downloaded) == archive_hash,
                    "Homebrew fetched a different archive")
            print(f"Selected {ARCHIVE}: sha256:{archive_hash}", flush=True)
        with scenario("install, link, version, SHA and licensing documents; coexist with dedicated GOBIN"):
            brew("install", "--cask", CASK)
            installed(1)
            require(not os.path.samefile(link, go_binary), "Homebrew resolved to the Go installation")
            read_shared(go_binary)
        with scenario("Homebrew revision 1 offline"):
            offline(link, VERSION, SOURCE_SHA)
        with scenario("reinstall the identical Cask version"):
            marker = caskroom / f"{VERSION},1" / "reinstall-witness"
            marker.touch(exist_ok=False)
            brew("reinstall", "--cask", CASK)
            require(not marker.exists(), "reinstall did not replace the staged directory")
            installed(1)
        with scenario("upgrade Cask recipe from revision 1 to 2"):
            recipe.write_text(second)
            brew("upgrade", "--cask", CASK)
            installed(2)
            require(not (caskroom / f"{VERSION},1").exists(), "old Cask revision survived upgrade")
        with scenario("Homebrew revision 2 offline"):
            offline(link, VERSION, SOURCE_SHA)
        with scenario("uninstall Cask and preserve the separate Go installation and synthetic data"):
            brew("uninstall", "--cask", CASK)
            removed()
            read_shared(go_binary)
        for label, source, kind in (
            ("ordinary file", third_party, "file"), ("valid symlink", third_party, "link"),
            ("dangling symlink", root / "missing", "link"), ("binary from go install", go_binary, "file"),
        ):
            with scenario(f"refuse Homebrew collision with {label}"):
                with obstacle(link, source, kind):
                    brew("install", "--cask", CASK, reject=r"file exists.*bin/clisati|EEXIST.*bin/clisati")
                removed()
        with scenario("uninstall preserves a replacement third-party symlink and its Go target"):
            brew("install", "--cask", CASK)
            installed(2)
            link.unlink()
            with obstacle(link, go_binary, "link"):
                brew("uninstall", "--cask", CASK)
                require(link.resolve(strict=True) == go_binary, "replacement symlink lost its target")
            removed()
            require(run([go_binary, "--version"], env=data_env).strip() ==
                    f"clisati version {PSEUDO_VERSION} (SHA {go_sha})", "Go installation changed after Homebrew removal")
    finally:
        with scenario("clean Cask, scoped trust and local tap"):
            try:
                if os.path.lexists(caskroom):
                    brew("uninstall", "--force", "--cask", CASK)
            finally:
                try:
                    if trusted:
                        brew("untrust", "--cask", CASK)
                        require(CASK not in brew("trust"), "Cask trust survived cleanup")
                finally:
                    shutil.rmtree(tap)
            require(not os.path.lexists(tap), "local tap survived cleanup")
            removed()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("source_sha")
    parser.add_argument("go_version")
    args = parser.parse_args()
    require(args.source_sha == SOURCE_SHA, "unexpected reference SHA")
    require(os.getuid() != 0 and os.geteuid() != 0, "Homebrew must run without root privileges")
    verify_native(TARGET)
    distro = platform.freedesktop_os_release()
    require(distro.get("ID") == "ubuntu" and distro.get("VERSION_ID") == "24.04", "expected Ubuntu 24.04")
    temporary = tempfile.TemporaryDirectory(prefix="clisati-install-", dir=args.work)
    root = Path(temporary.name)
    try:
        with scenario("go install by exact SHA: native ELF, module version and checksum"):
            go_binary, go_sha = qualify_go(root, args.go_version)
        with scenario("go install binary offline: help, version, training, PTY and data"):
            offline(go_binary, PSEUDO_VERSION, go_sha)
        data_home = root / "shared"
        data_home.mkdir()
        data_root, data_env = fixture(data_home)
        run([go_binary, "train"], env=data_env, input=b"pwd\n")
        run([go_binary, "prefs", "--language", "fr"], env=data_env)
        data = data_root / "clisati"
        require(set(json_files(data)) == {"progress.json", "preferences.json"}, "unexpected synthetic data")
        qualify_homebrew(args.work, root, go_binary, go_sha, data, data_env)
        with scenario("remove the dedicated GOBIN binary after checking synthetic data"):
            for name, content in sorted(json_files(data).items()):
                print(f"{name} SHA-256 after qualification: {hashlib.sha256(content).hexdigest()}", flush=True)
            go_binary.unlink()
            require(not os.path.lexists(go_binary), "Go executable survived cleanup")
    finally:
        with scenario("remove the temporary installation workspace, caches and synthetic data"):
            temporary.cleanup()
            require(not root.exists(), "temporary tools, caches or synthetic data survived cleanup")


if __name__ == "__main__":
    main()
