"""One-shot Installer qualification on disposable GitHub-hosted macOS 15 only."""

import argparse
import json
import os
import plistlib
import stat
import subprocess
import sys
import time
from pathlib import Path

import installation_macos as apple
import installation_pkg_reference as inputs
from apple_ci import ARCHS, digest
from installation_channels import (
    CASK,
    CASK_NAME,
    TAP,
    command,
    json_files,
    offline,
    scenario,
    tool_env,
)
from installation_reference import REPOSITORY, REPOSITORY_ID, check_checkout
from qualify import fixture, run, verify_native
from snapshot import ROOT, require, snapshot_version

REF = "refs/heads/build/p53-installation"
IDENTIFIER = "io.github.benabot.clisati"
PREFIX = Path("/usr/local")
FILES = tuple(PREFIX / name for name in inputs.FILES)
BINARY, LICENSE, NOTICES = FILES
DOCS = LICENSE.parent
RECEIPTS = Path("/private/var/db/receipts")
PLIST, BOM = (RECEIPTS / (IDENTIFIER + suffix) for suffix in (".plist", ".bom"))
PKGUTIL = ["/usr/sbin/pkgutil", "--volume", "/"]
ARCH = {"darwin_arm64": "ARM64", "darwin_amd64": "X64"}
SYSTEM = {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "LC_ALL": "C"}
PARENTS = (Path("/usr"), PREFIX, BINARY.parent, PREFIX / "share", DOCS.parent, DOCS)


def authorize(env, event, target):
    sha = env.get("GITHUB_SHA")
    snapshot_version(sha or "")
    require(target in ARCH and env.get("P53_TARGET") == target
            and env.get("RUNNER_ENVIRONMENT") == "github-hosted" and env.get("RUNNER_OS") == "macOS"
            and env.get("RUNNER_ARCH") == ARCH[target] and env.get("GITHUB_ACTIONS") == "true"
            and env.get("GITHUB_JOB") == env.get("CAMPAIGN") == "pkg"
            and env.get("GITHUB_EVENT_NAME") == "push" and env.get("GITHUB_RUN_ATTEMPT") == "1"
            and env.get("GITHUB_REF") == event["ref"] == REF
            and env.get("GITHUB_REPOSITORY") == event["repository"]["full_name"] == REPOSITORY
            and env.get("GITHUB_REPOSITORY_ID") == str(event["repository"]["id"]) == str(REPOSITORY_ID)
            and event["repository"]["fork"] is False and event["deleted"] is False and event["forced"] is False
            and env.get("GITHUB_WORKFLOW_REF") == f"{REPOSITORY}/.github/workflows/installation-qualification.yml@{REF}"
            and env.get("GITHUB_WORKFLOW_SHA") == env.get("APPROVED_SHA") == event["after"] == sha,
            "unauthorized Installer campaign")


def runner():
    target = os.getenv("P53_TARGET")
    require(sys.platform == "darwin" and os.getuid() != 0 and os.geteuid() != 0
            and os.getenv("RUNNER_ENVIRONMENT") == "github-hosted" and os.getenv("GITHUB_JOB") == "pkg",
            "requires the disposable macOS pkg job")
    authorize(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()), target)
    verify_native(target)
    require(subprocess.check_output(["/usr/bin/sw_vers", "-productVersion"], text=True).startswith("15."),
            "requires native macOS 15")
    check_checkout(ROOT, os.environ["GITHUB_SHA"])
    work = Path(os.environ["P53_WORK"])
    require(work == Path(os.environ["RUNNER_TEMP"]) / "clisati-p53b4" and work.is_absolute()
            and work.is_dir() and not work.is_symlink() and work.stat().st_uid == os.getuid()
            and not work.stat().st_mode & 0o077 and ROOT == (Path(os.environ["GITHUB_WORKSPACE"]) / "qualification").resolve()
            and Path.cwd() == ROOT, "unexpected campaign workspace")
    return work, target


def state(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(info.st_mode):
        value = os.readlink(path)
    elif stat.S_ISREG(info.st_mode):
        value = digest(path)
    else:
        require(stat.S_ISDIR(info.st_mode), f"unexpected type: {path}")
        value = tuple(sorted(item.name for item in path.iterdir()))
    acl = subprocess.check_output(["/bin/ls", "-ldebn", path])
    return (info.st_dev, info.st_ino, info.st_nlink, info.st_uid, info.st_gid, info.st_mode, info.st_mtime_ns,
            acl, value, subprocess.check_output(["/usr/bin/xattr", "-slx", path]))


def absent(*paths):
    for path in paths:
        try:
            path.lstat()
        except FileNotFoundError:
            continue
        raise ValueError(f"occupied path, refusing to proceed: {path}")


def no_receipt():
    absent(PLIST, BOM)
    ids = subprocess.check_output([*PKGUTIL, "--pkgs"], text=True, timeout=30).splitlines()
    require(IDENTIFIER not in ids, "Clisati receipt already present")


def validate_receipt(info, product, rows, files):
    require(info["pkgid"] == IDENTIFIER and info["pkg-version"] == product.version
            and info["volume"] == "/" and info["install-location"] in ("usr/local", "/usr/local")
            and info["install-time"] > 0, "unexpected Installer receipt")
    # Installer can discard pkgbuild's empty AppleDouble entries. Only ignore
    # exact metadata rows already validated by apple-payload.py.
    metadata = {row for row in product.bom if "/._" in row.split("\t")[0] and row.endswith("\t0\t0")}
    require(len(rows) == len(set(rows)) and set(rows) - metadata == set(product.bom) - metadata,
            "installed BOM differs from verified component")
    optional = {row.split("\t")[0][2:] for row in metadata}
    require(len(files) == len(set(files)) and set(files) - optional == set(inputs.FILES),
            "receipt files differ from payload")
    return optional


def validate_file(path, expected, mode):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == info.st_gid == 0
            and stat.S_IMODE(info.st_mode) == mode and path.read_bytes() == expected,
            f"unexpected installed file: {path}")


def guard(product):
    # This read-only preflight never counts as an Installer refusal. Also protect
    # the historical package and removal with the exact current path checks.
    script = product.path.parent / "inspection/component.pkg/Scripts/preinstall"
    require(script.read_bytes() == (ROOT / "scripts/apple-preinstall.sh").read_bytes()
            and script.with_name("version").read_text() == product.version + "\n", "guard differs")
    return subprocess.run(["/bin/bash", script, product.path, PREFIX, "/"], check=False, env=SYSTEM,
                          capture_output=True, text=True, timeout=30)


def verify_install(product, current):
    require(digest(product.path) == product.checksum, "PKG changed")
    result = guard(current)
    require(result.returncode == 0, f"unsafe installation: {result.stderr}")
    info = plistlib.loads(subprocess.check_output([*PKGUTIL, "--pkg-info-plist", IDENTIFIER]))
    files = subprocess.check_output([*PKGUTIL, "--only-files", "--files", IDENTIFIER], text=True).splitlines()
    metadata = validate_receipt(info, product, inputs.bom_rows(BOM), files)
    absent(*(PREFIX / name for name in metadata))
    for path, content, mode in zip(FILES, product.contents, (0o755, 0o644, 0o644), strict=True):
        validate_file(path, content, mode)
    print(f"OK receipt {IDENTIFIER} {product.version} on / at /usr/local, BOM and three root:wheel files", flush=True)
    return info["install-time"]


def check_refusal(code, text, expected):
    reasons = {line.split("Clisati Installer: ", 1)[1].strip()
               for line in text.splitlines() if "Clisati Installer: " in line}
    require(code > 0 and reasons == {expected}, f"expected guard refusal {expected!r}, got exit {code}, {reasons}")
    print(f"Installer exit {code}, Clisati Installer: {expected}", flush=True)


def topology():
    for path in (Path("/"), Path("/System/Volumes/Data"), *PARENTS, Path("/private"),
                 Path("/private/var"), RECEIPTS.parent, RECEIPTS, Path("/opt/homebrew")):
        if os.path.lexists(path):
            print(f"{path} st_dev={path.lstat().st_dev}", flush=True)
            subprocess.run(["/bin/ls", "-ldebn", path], check=True)
    for mount in ("/", "/System/Volumes/Data"):
        info = plistlib.loads(subprocess.check_output(["/usr/sbin/diskutil", "info", "-plist", mount]))
        print({key: info.get(key) for key in ("MountPoint", "DeviceIdentifier", "APFSVolumeGroupID",
                                            "APFSVolumeGroupUUID", "GlobalPermissionsEnabled")}, flush=True)


class Campaign:
    def __init__(self, work, target, packages):
        self.work, self.target, self.packages = work, target, packages
        self.snapshot = packages["0.0.0"]
        home = work / "shared"
        home.mkdir()
        data, self.env = fixture(home)
        self.data = data / "clisati"
        binary = work / "universal/clisati"
        run([binary, "train"], env=self.env, input=b"pwd\n")
        run([binary, "prefs", "--language", "fr"], env=self.env)
        self.saved = json_files(self.data)
        require(set(self.saved) == {"progress.json", "preferences.json"}, "missing synthetic data")
        self.witness = work / "third-party"
        self.witness.write_text("Clisati third-party witness\n")
        self.witness_state = state(self.witness)

    def root(self, *args, check=True):
        # Only absolute system tools. No user command, login shell, token or elevated Python.
        require(sys.platform == "darwin" and os.getuid() != 0 and os.geteuid() != 0
                and os.getenv("RUNNER_ENVIRONMENT") == "github-hosted" and not os.getenv("GH_TOKEN")
                and not os.getenv("GITHUB_TOKEN"), "invalid privilege boundary")
        authorize(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()), self.target)
        return subprocess.run(["/usr/bin/sudo", "-n", *args], env=SYSTEM, check=check, timeout=150,
                              capture_output=True, text=True, errors="replace")

    def preserved(self, binary=None, sha=None):
        if binary:
            cpu = ARCHS[self.target.split("_")[1]]
            shown = run(["/usr/bin/arch", "-" + cpu, binary, "--version"], env=self.env).strip()
            require(shown == f"clisati version {snapshot_version(sha)} (SHA {sha})", "wrong native version")
            print(f"{binary} {cpu} {shown}", flush=True)
            require("Exercices acquis : 1" in run([binary, "stats"], env=self.env)
                    and "Premiers pas Unix" in run([binary, "chapters"], env=self.env), "shared data unreadable")
        require(json_files(self.data) == self.saved and state(self.witness) == self.witness_state,
                "synthetic JSON or third-party witness changed")

    def installer(self, product, expected=None):
        require(digest(product.path) == product.checksum, "package changed before Installer")
        log = Path("/private/var/log/install.log")
        cursor = log.stat() if expected and log.is_file() and os.access(log, os.R_OK) else None
        result = self.root("/usr/sbin/installer", "-dumplog", "-pkg", product.path, "-target", "/", check=False)
        text = result.stdout + "\n" + result.stderr
        print(result.stdout.strip(), flush=True)
        if expected is not None:
            # Some Installer versions send script stderr only to install.log.
            # Never reuse a previous refusal or print unrelated system logs.
            if cursor and "Clisati Installer:" not in text:
                with log.open("rb") as stream:
                    require(os.fstat(stream.fileno()).st_ino == cursor.st_ino, "Installer log rotated")
                    stream.seek(cursor.st_size)
                    for _ in range(10):
                        lines = stream.read().decode(errors="replace").splitlines()
                        text += "\n" + "\n".join(line for line in lines if "Clisati Installer:" in line)
                        if "Clisati Installer:" in text:
                            break
                        time.sleep(0.2)
            check_refusal(result.returncode, text, expected)
        elif result.returncode:
            for line in text.splitlines():
                if "Clisati Installer:" in line:
                    print(line, flush=True)
            result.check_returncode()

    def install(self, product, previous=None, smoke=False):
        with scenario(f"install {product.sha[:7]} package {product.version}"):
            current = self.packages[product.version]
            if previous:
                stamp = verify_install(previous, self.packages[previous.version])
                if previous.version == product.version:
                    time.sleep(1.1)  # distinguish a real reinstall from a no-op, even with second resolution
            else:
                guard(self.snapshot).check_returncode()
                no_receipt()
                absent(*FILES)
                if product.sha == apple.APPLE_SHA:
                    absent(DOCS)
                # No existing AppleDouble sibling may be overwritten, either.
                absent(*(item.with_name("._" + item.name) for item in (*PARENTS[2:], *FILES)))
            self.installer(product)
            new_stamp = verify_install(product, current)
            if previous and previous.version == product.version:
                require(new_stamp > stamp, "receipt not refreshed on reinstall")
            inputs.quarantine(BINARY)
            self.preserved(BINARY, product.sha)
            if smoke:
                offline(BINARY, snapshot_version(product.sha), product.sha, self.target)
                self.preserved()

    def remove(self, product):
        with scenario(f"targeted removal {product.sha[:7]} {product.version}"):
            self.preserved()
            verify_install(product, self.packages[product.version])
            for path in FILES:
                self.root("/bin/rm", path)
            absent(*FILES)
            self.preserved()
            self.root(*PKGUTIL, "--forget", IDENTIFIER)
            no_receipt()
            absent(*FILES)
            self.preserved()

    def reject(self, product, reason, *extra):
        with scenario(f"real Installer refusal: {reason}"):
            paths = (*FILES, DOCS, PLIST, BOM, *extra)
            before = {path: state(path) for path in paths}
            self.installer(product, reason)
            if before[PLIST] is None and before[BOM] is None:
                no_receipt()
            for path, saved in before.items():
                require(saved == state(path), f"protected path changed after refusal: {path}")
            self.preserved()

    def installed_refusals(self, product):
        self.reject(self.packages["1.0.999"], "Downgrade 1.0.1999 to 1.0.999. Remove the installed PKG first.")
        saved = DOCS / "clisati-p53b4-saved"
        absent(saved)
        # Only the campaign's own original and receipt. Preserve their bytes.
        for item in (LICENSE, BOM):
            verify_install(product, product)
            self.root("/bin/ln", item, saved)
            self.reject(product, f"Unexpected link count: {item}", saved)
            require(saved.samefile(item), "hardlink witness changed")
            self.root("/bin/rm", saved)
        verify_install(product, product)
        self.root("/bin/mv", LICENSE, saved)
        self.root("/bin/cp", NOTICES, LICENSE)
        validate_file(LICENSE, product.contents[2], 0o644)
        self.reject(product, f"File differs from the installed receipt: {LICENSE}", saved)
        self.root("/bin/mv", saved, LICENSE)
        verify_install(product, product)

    def unowned_refusals(self):
        # The leaf directory was absent at startup and created by this campaign.
        # Never change a shared prefix or an existing Homebrew directory.
        no_receipt()
        absent(*FILES)
        require(not list(DOCS.iterdir()) and DOCS.stat().st_uid == 0
                and stat.S_IMODE(DOCS.stat().st_mode) == 0o755, "unexpected documentation directory")
        marker = DOCS / "third-party"
        self.root("/usr/bin/touch", marker)
        original = state(marker)
        for tool, option, reset, reason in (
            ("/usr/sbin/chown", str(os.getuid()), "0", "Path is not owned by root"),
            ("/bin/chmod", "0775", "0755", "Path is writable by group or others"),
            ("/bin/chmod", "0757", "0755", "Path is writable by group or others"),
        ):
            self.root(tool, option, DOCS)
            self.reject(self.snapshot, f"{reason}: {DOCS}", marker)
            self.root(tool, reset, DOCS)
        self.root("/bin/chmod", "+a", "everyone allow add_file,add_subdirectory,delete_child", DOCS)
        self.reject(self.snapshot, f"ACL on privileged path: {DOCS}", marker)
        self.root("/usr/bin/xattr", "-w", "com.clisati.fixture", "synthetic", DOCS)
        self.reject(self.snapshot, f"ACL on privileged path: {DOCS}", marker)
        self.root("/bin/chmod", "-N", DOCS)
        self.root("/usr/bin/xattr", "-d", "com.clisati.fixture", DOCS)
        redirected = DOCS.with_name("clisati-p53b4-redirect")
        absent(redirected)
        self.root("/bin/mv", DOCS, redirected)
        self.root("/bin/ln", "-s", redirected, DOCS)
        self.reject(self.snapshot, f"Conflicting directory: {DOCS}", redirected, redirected / marker.name)
        self.root("/bin/rm", DOCS)
        self.root("/bin/mv", redirected, DOCS)
        for target in (marker, DOCS / "missing"):
            absent(BINARY)
            self.root("/bin/ln", "-s", target, BINARY)
            self.reject(self.snapshot, f"Cannot replace unowned path: {BINARY}", marker)
            self.root("/bin/rm", BINARY)
        absent(LICENSE)
        self.root("/usr/bin/touch", LICENSE)
        self.reject(self.snapshot, f"Cannot replace unowned path: {LICENSE}", marker)
        self.root("/bin/rm", LICENSE)
        require(state(marker) == original, "third-party marker changed")
        self.root("/bin/rm", marker)
        no_receipt()
        absent(*FILES)
        guard(self.snapshot).check_returncode()

    def cask(self, blocked=None):
        prefix = apple.PREFIXES[self.target]
        link = prefix / "bin/clisati"
        env = tool_env(self.work / "brew-home") | {
            "XDG_CONFIG_HOME": str(self.work / "brew-config"), "HOMEBREW_CACHE": str(self.work / "brew-cache"),
            "HOMEBREW_NO_AUTO_UPDATE": "1", "HOMEBREW_NO_ANALYTICS": "1", "HOMEBREW_NO_SUDO": "1",
            "HOMEBREW_NO_COLOR": "1", "HOMEBREW_NO_INSTALL_CLEANUP": "1",
        }

        def brew(*args, **kwargs):
            return command([prefix / "bin/brew", *args], env, **kwargs)

        brew("--version")
        require(Path(brew("--prefix")) == prefix, "unexpected Homebrew prefix")
        tap = Path(brew("--repository")) / "Library/Taps/benabot" / f"homebrew-{CASK_NAME}"
        room = prefix / "Caskroom" / CASK_NAME
        require(Path(brew("--caskroom")) == room.parent, "unexpected Caskroom")
        absent(tap, room, link)
        recipe = tap / "Casks" / f"{CASK_NAME}.rb"
        recipe.parent.mkdir(parents=True)
        recipe.write_bytes((self.work / "apple/clisati-test-1.rb").read_bytes())
        brew("trust", "--cask", CASK)
        trusted = brew("trust")
        require(CASK in trusted and TAP not in trusted.split(), "wrong Cask trust scope")

        def installed():
            binary = room / f"{apple.VERSION},1/clisati"
            require(link.is_symlink() and link.resolve(strict=True) == binary.resolve(strict=True), "wrong Cask link")
            apple.verify_signed_binary(binary, self.work / "apple/archives", self.target)
            self.preserved(link, apple.APPLE_SHA)

        if link == BINARY and not blocked:
            with scenario("PKG first, refuse shared Homebrew link"):
                self.install(self.snapshot)
                before = [state(path) for path in (*FILES, PLIST, BOM)]
                brew("install", "--cask", CASK, reject=r"file exists.*bin/clisati|EEXIST.*bin/clisati")
                require([state(path) for path in (*FILES, PLIST, BOM)] == before, "Cask changed PKG")
                absent(room)
                self.preserved(BINARY, inputs.SHA)
                self.remove(self.snapshot)
        if link == BINARY and not os.access(link.parent, os.W_OK):
            print("BLOCKED Homebrew-first: bin is not writable by the Homebrew user", flush=True)
        else:
            with scenario("Homebrew first, preserve the native Cask across PKG operations"):
                brew("install", "--cask", CASK)
                installed()
                original = state(link)
                if link == BINARY:
                    self.reject(self.snapshot, blocked or f"Cannot replace unowned path: {BINARY}")
                    no_receipt()
                else:
                    self.install(self.snapshot)
                    installed()
                    paths = command(["/bin/bash", "--noprofile", "--norc", "-c", "type -a clisati"],
                                    {"PATH": f"{link.parent}:{BINARY.parent}"})
                    require([line.split()[-1] for line in paths.splitlines()] == [str(link), str(BINARY)],
                            "unexpected binary resolution")
                    self.remove(self.snapshot)
                require(state(link) == original, "Homebrew link changed")
                installed()
                if link != BINARY:
                    self.install(self.snapshot)
                brew("uninstall", "--cask", CASK)
                absent(link, room)
                self.preserved()
                if link != BINARY:
                    verify_install(self.snapshot, self.snapshot)
                    self.preserved(BINARY, inputs.SHA)
                    self.remove(self.snapshot)
        brew("untrust", "--cask", CASK)
        require(CASK not in brew("trust"), "Cask trust survived cleanup")
        recipe.unlink()
        recipe.parent.rmdir()
        tap.rmdir()

    def qualify(self, signed):
        topology()
        # Refuse even a dangling link or a pre-existing directory at our private leaf.
        for parent in PARENTS:
            if os.path.lexists(parent):
                require(stat.S_ISDIR(parent.lstat().st_mode), f"redirected prefix: {parent}")
        absent(DOCS, *FILES)
        no_receipt()
        preflight = guard(self.snapshot)
        if preflight.returncode:
            reason = preflight.stderr.strip().removeprefix("Clisati Installer: ")
            print(f"BLOCKED historical installation and positive cycle: {reason}", flush=True)
            permitted = {f"{why}: {path}" for path in PARENTS
                         for why in ("Path is not owned by root", "Path is writable by group or others",
                                     "ACL on privileged path")}
            if reason in permitted:
                self.reject(self.snapshot, reason)
                no_receipt()
                if self.target == "darwin_amd64":
                    self.cask(reason)
            raise RuntimeError("no trusted prefix for positive Installer qualification")
        self.install(signed, smoke=True)
        self.remove(signed)
        self.unowned_refusals()
        previous = None
        for version in ("0.0.0", "0.0.0", "1.0.1", "1.0.999", "1.0.1001", "1.0.1999"):
            current = self.packages[version]
            self.install(current, previous, smoke=previous is None)
            previous = current
        self.installed_refusals(previous)
        self.remove(previous)
        lower = self.packages["1.0.1"]
        self.install(lower, smoke=True)
        self.remove(lower)
        self.cask()
        no_receipt()
        absent(*FILES)
        self.preserved()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "qualify"))
    args = parser.parse_args()
    work, target = runner()
    if args.phase == "fetch":
        inputs.fetch(work, target)
        return
    require(not os.getenv("GH_TOKEN") and not os.getenv("GITHUB_TOKEN"), "unexpected token")
    with scenario("verify historical Apple package and native Cask archive"):
        apple.verify(work / "apple", target, ROOT.parent / "reference")
        signed = inputs.historical(work / "apple")
    with scenario("verify Snapshot and build five guarded recipes"):
        packages = inputs.recipes(work, ROOT.parent / "snapshot")
    Campaign(work, target, packages).qualify(signed)


if __name__ == "__main__":
    main()
