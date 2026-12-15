"""One-shot Installer qualification on disposable GitHub-hosted macOS 15 only."""

import argparse
import json
import os
import plistlib
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path
from xml.parsers.expat import ExpatError

import installation_macos as apple
import installation_pkg_reference as inputs
from apple_ci import ARCHS, digest
from installation_apfs import SYSTEM, authorize, isolated_volume, runner
from installation_channels import json_files, offline, scenario
from qualify import fixture, run
from snapshot import ROOT, require, snapshot_version

IDENTIFIER = "io.github.benabot.clisati"
INSTALLER = "/usr/sbin/installer"


class Layout:
    def __init__(self, volume):
        self.volume = volume
        self.mount = volume.mount
        self.prefix = self.mount / "usr/local"
        self.files = tuple(self.prefix / name for name in inputs.FILES)
        self.binary, self.license, self.notices = self.files
        self.docs = self.license.parent
        self.receipts = self.mount / "private/var/db/receipts"
        self.plist, self.bom = (self.receipts / (IDENTIFIER + suffix) for suffix in (".plist", ".bom"))
        self.pkgutil = ["/usr/sbin/pkgutil", "--volume", self.mount]

    def check_receipts(self):
        alias = self.mount / "var"
        self.volume.contains(alias, link=True)
        require(alias.is_symlink() and alias.lstat().st_uid == 0 and os.readlink(alias) == "private/var",
                "unexpected /var on APFS image")
        self.volume.contains(self.receipts)
        for path in (self.plist, self.bom):
            self.volume.contains(path, missing=True)

    def check_command(self, args, products):
        self.volume.check()
        tool = args[0]
        if tool == INSTALLER:
            require(len(args) == 6 and args[1:3] == ("-dumplog", "-pkg")
                    and args[4:] == ("-target", self.mount) and args[3] in products
                    and digest(args[3]) == products[args[3]], "unverified package or wrong Installer target")
            self.check_receipts()
            return
        if tool == self.pkgutil[0]:
            require(args == (*self.pkgutil, "--forget", IDENTIFIER), "wrong receipt operation")
            self.check_receipts()
            return
        # The only non-absolute symlink operand is the exact macOS /var alias.
        if args == ("/bin/ln", "-s", "private/var", self.mount / "var"):
            self.volume.contains(self.mount / "private/var")
            self.volume.contains(args[-1], missing=True)
            absent(args[-1])
            return
        prefixes = {
            ("/bin/mkdir", "-m", "0755"): 1, ("/bin/rm",): 1, ("/usr/bin/touch",): 1,
            ("/bin/ln", "-s"): 2, ("/bin/ln",): 2, ("/bin/mv",): 2, ("/bin/cp",): 2,
            ("/usr/sbin/chown", str(os.getuid())): 1, ("/usr/sbin/chown", "0"): 1,
            ("/bin/chmod", "0775"): 1, ("/bin/chmod", "0757"): 1, ("/bin/chmod", "0755"): 1,
            ("/bin/chmod", "+a", "everyone allow add_file,add_subdirectory,delete_child"): 1,
            ("/bin/chmod", "-N"): 1,
            ("/usr/bin/xattr", "-w", "com.clisati.fixture", "synthetic"): 1,
            ("/usr/bin/xattr", "-d", "com.clisati.fixture"): 1,
        }
        count = next((n for prefix, n in prefixes.items() if args[:-n] == prefix), None)
        require(count and all(isinstance(item, Path) for item in args[-count:]), "unexpected privileged command")
        for path in args[-count:]:
            self.volume.contains(path, missing=True, link=tool == "/bin/rm")
        if tool in ("/bin/chmod", "/usr/sbin/chown", "/usr/bin/xattr"):
            require(args[-1] == self.docs, "permission change outside the fixture directory")


def query(args):
    # Read-only probes on the disposable image. Escape newlines and bound log output.
    result = subprocess.run(args, capture_output=True, env=SYSTEM, timeout=45, check=False)
    print(f"{' '.join(map(str, args))} exit={result.returncode} "
          f"stdout={result.stdout[:1024]!r} stderr={result.stderr[:1024]!r}", flush=True)
    return result


def query_list(result, operation):
    require(result.returncode == 0, f"stop APFS: {operation} failed with exit {result.returncode}")
    try:
        values = plistlib.loads(result.stdout)
    except (plistlib.InvalidFileException, ExpatError, ValueError) as error:
        raise ValueError(f"stop APFS: invalid {operation} plist") from error
    require(isinstance(values, list), f"stop APFS: expected a list from {operation}")
    return values


def require_target(product, mount):
    print(f"Installer {product.sha[:7]} {product.version} requested mount={mount}", flush=True)
    domains = query([INSTALLER, "-dominfo", "-plist", "-pkg", product.path])
    volumes = query([INSTALLER, "-volinfo", "-plist", "-pkg", product.path])
    offered = query_list(volumes, "installer -volinfo")
    require(all(isinstance(row, dict) and isinstance(row.get("MountPoint"), str) for row in offered),
            "stop APFS: invalid Installer mount points")
    paths = [row["MountPoint"] for row in offered]
    matches = sum(path in (str(mount), str(mount) + "/") for path in paths)
    print(f"Installer mount points={paths!r} matches={matches}", flush=True)
    require(mount != Path("/") and matches == 1,
            "stop APFS: Installer does not uniquely offer the isolated volume, use a clean macOS VM")
    print(f"Installer domains={query_list(domains, 'installer -dominfo')!r}", flush=True)


def boot_unchanged():
    # Refuse an occupied runner. No privileged action ever targets its startup volume.
    absent(*(Path("/usr/local") / name for name in inputs.FILES), Path("/usr/local/share/doc/clisati"),
           *(Path("/private/var/db/receipts") / (IDENTIFIER + suffix) for suffix in (".plist", ".bom")))
    require(IDENTIFIER not in subprocess.check_output(
        ["/usr/sbin/pkgutil", "--volume", "/", "--pkgs"], text=True, timeout=30).splitlines(),
        "startup volume receipt changed")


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


def no_receipt(layout, *, initial=False):
    layout.volume.check()
    layout.check_receipts()
    absent(layout.plist, layout.bom)
    if initial:
        # Only the directory just created by this job can have this baseline.
        require(not any(layout.receipts.iterdir()), "stop APFS: initial receipt directory is not empty")
        plain = query([*layout.pkgutil, "--pkgs"])
    # An empty text listing can exit 1. Always require a successful, explicit
    # empty array, including after a refusal or --forget on this single-product image.
    inventory = query([*layout.pkgutil, "--pkgs-plist"])
    require(not inventory.stderr, "stop APFS: pkgutil reported a receipt database diagnostic")
    require(query_list(inventory, "pkgutil --pkgs-plist") == [], "stop APFS: unexpected receipt on image")
    if initial:
        require(plain.returncode in (0, 1) and not plain.stdout and not plain.stderr,
                "stop APFS: initial pkgutil text query failed or conflicts with the empty plist")
        print("OK new APFS image: readable empty directory and empty pkgutil plist", flush=True)


def validate_receipt(info, product, rows, files, mount):
    require(info["pkgid"] == IDENTIFIER and info["pkg-version"] == product.version
            and mount != Path("/") and info["volume"] in (str(mount), str(mount) + "/")
            and info["install-location"] in ("usr/local", "/usr/local")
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


def guard(product, layout):
    layout.volume.check()
    # This read-only preflight never counts as an Installer refusal. Also protect
    # the historical package and removal with the exact current path checks.
    script = product.path.parent / "inspection/component.pkg/Scripts/preinstall"
    require(script.read_bytes() == (ROOT / "scripts/apple-preinstall.sh").read_bytes()
            and script.with_name("version").read_text() == product.version + "\n", "guard differs")
    result = subprocess.run(["/bin/bash", script, product.path, layout.prefix, layout.mount], check=False,
                            env=SYSTEM, capture_output=True, text=True, timeout=30)
    require(result.returncode == 0, f"unsafe APFS preflight: {result.stderr}")



def verify_install(product, current, layout):
    layout.check_receipts()
    for path in (*layout.files, layout.plist, layout.bom):
        layout.volume.contains(path)
    require(digest(product.path) == product.checksum, "PKG changed")
    guard(current, layout)
    info = plistlib.loads(subprocess.check_output([*layout.pkgutil, "--pkg-info-plist", IDENTIFIER]))
    files = subprocess.check_output([*layout.pkgutil, "--only-files", "--files", IDENTIFIER], text=True).splitlines()
    metadata = validate_receipt(info, product, inputs.bom_rows(layout.bom), files, layout.mount)
    absent(*(layout.prefix / name for name in metadata))
    for path, content, mode in zip(layout.files, product.contents, (0o755, 0o644, 0o644), strict=True):
        validate_file(path, content, mode)
    print(f"OK receipt {IDENTIFIER} {product.version} on {layout.mount} at /usr/local, BOM and three root:wheel files", flush=True)
    return info["install-time"]


def check_refusal(code, text, expected):
    reasons = {line.split("Clisati Installer: ", 1)[1].strip()
               for line in text.splitlines() if "Clisati Installer: " in line}
    require(code > 0 and reasons == {expected}, f"expected guard refusal {expected!r}, got exit {code}, {reasons}")
    print(f"Installer exit {code}, Clisati Installer: {expected}", flush=True)


def topology():
    for path in (Path("/"), Path("/System/Volumes/Data"), Path("/usr/local/bin"), Path("/private"),
                 Path("/private/var"), Path("/private/var/db/receipts"), Path("/opt/homebrew")):
        if os.path.lexists(path):
            print(f"{path} st_dev={path.lstat().st_dev}", flush=True)
            subprocess.run(["/bin/ls", "-ldebn", path], check=True)
    for mount in ("/", "/System/Volumes/Data"):
        info = plistlib.loads(subprocess.check_output(["/usr/sbin/diskutil", "info", "-plist", mount]))
        print({key: info.get(key) for key in ("MountPoint", "DeviceIdentifier", "APFSVolumeGroupID",
                                            "APFSVolumeGroupUUID", "GlobalPermissionsEnabled")}, flush=True)


class InstallerSession:
    def __init__(self, target, products, volume):
        self.target = target
        self.layout = Layout(volume)
        self.products = {item.path: item.checksum for item in products}

    def root(self, *args, check=True):
        # Only absolute system tools. No user command, login shell, token or elevated Python.
        require(sys.platform == "darwin" and os.getuid() != 0 and os.geteuid() != 0
                and os.getenv("RUNNER_ENVIRONMENT") == "github-hosted" and not os.getenv("GH_TOKEN")
                and not os.getenv("GITHUB_TOKEN"), "invalid privilege boundary")
        authorize(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()), self.target)
        self.layout.check_command(args, self.products)
        try:
            return subprocess.run(["/usr/bin/sudo", "-n", *args], env=SYSTEM, check=check, timeout=150,
                                  capture_output=True, text=True, errors="replace")
        finally:
            boot_unchanged()

    def installer(self, product, expected=None):
        require(digest(product.path) == product.checksum, "package changed before Installer")
        log = Path("/private/var/log/install.log")
        cursor = log.stat() if expected and log.is_file() and os.access(log, os.R_OK) else None
        result = self.root(INSTALLER, "-dumplog", "-pkg", product.path, "-target", self.layout.mount, check=False)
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

    def prepare(self, guarded):
        layout = self.layout
        volume = layout.volume
        # Validate the mount and /Volumes using the unchanged production guard.
        guard(guarded, layout)
        for relative in ("private", "private/var", "private/var/db", "private/var/db/receipts",
                         "usr", "usr/local", "usr/local/bin"):
            path = layout.mount / relative
            absent(path)
            self.root("/bin/mkdir", "-m", "0755", path)
            volume.contains(path)
            item = path.lstat()
            require(item.st_uid == item.st_gid == 0 and stat.S_IMODE(item.st_mode) == 0o755,
                    f"unsafe new directory: {path}")
        self.root("/bin/ln", "-s", "private/var", layout.mount / "var")
        guard(guarded, layout)
        no_receipt(layout, initial=True)


class Campaign(InstallerSession):
    def __init__(self, work, target, packages, signed, volume):
        super().__init__(target, (signed, *packages.values()), volume)
        self.work, self.packages = work, packages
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

    def install(self, product, previous=None, smoke=False):
        with scenario(f"install {product.sha[:7]} package {product.version}"):
            current = self.packages[product.version]
            if previous:
                stamp = verify_install(previous, self.packages[previous.version], self.layout)
                if previous.version == product.version:
                    time.sleep(1.1)  # distinguish a real reinstall from a no-op, even with second resolution
            else:
                guard(self.snapshot, self.layout)
                no_receipt(self.layout)
                absent(*self.layout.files)
                if product.sha == apple.APPLE_SHA:
                    absent(self.layout.docs)
                directories = (self.layout.binary.parent, self.layout.prefix / "share",
                               self.layout.docs.parent, self.layout.docs)
                absent(*(item.with_name("._" + item.name) for item in (*directories, *self.layout.files)))
            self.installer(product)
            new_stamp = verify_install(product, current, self.layout)
            if previous and previous.version == product.version:
                require(new_stamp > stamp, "receipt not refreshed on reinstall")
            inputs.quarantine(self.layout.binary)
            self.preserved(self.layout.binary, product.sha)
            if smoke:
                offline(self.layout.binary, snapshot_version(product.sha), product.sha, self.target)
                self.preserved()

    def remove(self, product):
        with scenario(f"targeted removal {product.sha[:7]} {product.version}"):
            self.preserved()
            verify_install(product, self.packages[product.version], self.layout)
            for path in self.layout.files:
                self.root("/bin/rm", path)
            absent(*self.layout.files)
            self.preserved()
            self.root(*self.layout.pkgutil, "--forget", IDENTIFIER)
            no_receipt(self.layout)
            absent(*self.layout.files)
            self.preserved()

    def reject(self, product, reason, *extra):
        with scenario(f"real Installer refusal: {reason}"):
            paths = (*self.layout.files, self.layout.docs, self.layout.plist, self.layout.bom, *extra)
            before = {path: state(path) for path in paths}
            self.installer(product, reason)
            if before[self.layout.plist] is None and before[self.layout.bom] is None:
                no_receipt(self.layout)
            for path, saved in before.items():
                require(saved == state(path), f"protected path changed after refusal: {path}")
            self.preserved()

    def installed_refusals(self, product):
        self.reject(self.packages["1.0.999"], "Downgrade 1.0.1999 to 1.0.999. Remove the installed PKG first.")
        saved = self.layout.docs / "clisati-p53b4-saved"
        absent(saved)
        # Only the campaign's own original and receipt. Preserve their bytes.
        for item in (self.layout.license, self.layout.bom):
            verify_install(product, product, self.layout)
            self.root("/bin/ln", item, saved)
            self.reject(product, f"Unexpected link count: {item}", saved)
            require(saved.samefile(item), "hardlink witness changed")
            self.root("/bin/rm", saved)
        verify_install(product, product, self.layout)
        self.root("/bin/mv", self.layout.license, saved)
        self.root("/bin/cp", self.layout.notices, self.layout.license)
        validate_file(self.layout.license, product.contents[2], 0o644)
        self.reject(product, f"File differs from the installed receipt: {self.layout.license}", saved)
        self.root("/bin/mv", saved, self.layout.license)
        verify_install(product, product, self.layout)

    def unowned_refusals(self):
        # The leaf directory was absent at startup and created by this campaign.
        # Never change a shared prefix or an existing Homebrew directory.
        no_receipt(self.layout)
        absent(*self.layout.files)
        require(not list(self.layout.docs.iterdir()) and self.layout.docs.stat().st_uid == 0
                and stat.S_IMODE(self.layout.docs.stat().st_mode) == 0o755, "unexpected documentation directory")
        marker = self.layout.docs / "third-party"
        self.root("/usr/bin/touch", marker)
        original = state(marker)
        for tool, option, reset, reason in (
            ("/usr/sbin/chown", str(os.getuid()), "0", "Path is not owned by root"),
            ("/bin/chmod", "0775", "0755", "Path is writable by group or others"),
            ("/bin/chmod", "0757", "0755", "Path is writable by group or others"),
        ):
            self.root(tool, option, self.layout.docs)
            self.reject(self.snapshot, f"{reason}: {self.layout.docs}", marker)
            self.root(tool, reset, self.layout.docs)
        self.root("/bin/chmod", "+a", "everyone allow add_file,add_subdirectory,delete_child", self.layout.docs)
        self.reject(self.snapshot, f"ACL on privileged path: {self.layout.docs}", marker)
        self.root("/usr/bin/xattr", "-w", "com.clisati.fixture", "synthetic", self.layout.docs)
        self.reject(self.snapshot, f"ACL on privileged path: {self.layout.docs}", marker)
        self.root("/bin/chmod", "-N", self.layout.docs)
        self.root("/usr/bin/xattr", "-d", "com.clisati.fixture", self.layout.docs)
        redirected = self.layout.docs.with_name("clisati-p53b4-redirect")
        absent(redirected)
        self.root("/bin/mv", self.layout.docs, redirected)
        self.root("/bin/ln", "-s", redirected, self.layout.docs)
        self.reject(self.snapshot, f"Conflicting directory: {self.layout.docs}", redirected, redirected / marker.name)
        self.root("/bin/rm", self.layout.docs)
        self.root("/bin/mv", redirected, self.layout.docs)
        for target in (marker, self.layout.docs / "missing"):
            absent(self.layout.binary)
            self.root("/bin/ln", "-s", target, self.layout.binary)
            self.reject(self.snapshot, f"Cannot replace unowned path: {self.layout.binary}", marker)
            self.root("/bin/rm", self.layout.binary)
        absent(self.layout.license)
        self.root("/usr/bin/touch", self.layout.license)
        self.reject(self.snapshot, f"Cannot replace unowned path: {self.layout.license}", marker)
        self.root("/bin/rm", self.layout.license)
        require(state(marker) == original, "third-party marker changed")
        self.root("/bin/rm", marker)
        no_receipt(self.layout)
        absent(*self.layout.files)
        guard(self.snapshot, self.layout)

    def qualify(self, signed):
        layout = self.layout
        volume = layout.volume
        volume.check()
        # Determine eligibility before even the guard's read-only receipt lookup.
        for product in (signed, *self.packages.values()):
            require_target(product, layout.mount)
        self.prepare(self.snapshot)
        # Prove the real $3 via a refusal naming our unique mount before the unguarded package.
        absent(*layout.files, layout.docs)
        self.root("/usr/bin/touch", layout.binary)
        self.reject(self.snapshot, f"Cannot replace unowned path: {layout.binary}")
        self.root("/bin/rm", layout.binary)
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
        no_receipt(self.layout)
        absent(*self.layout.files)
        self.preserved()


def interrupt(signum, _frame):
    raise SystemExit(f"interrupted by signal {signum}")


def qualify_rc2(work, target):
    with scenario("verify the original RC2 package"):
        product = inputs.verify_rc2(work)
    with isolated_volume(boot_unchanged) as volume:
        session = InstallerSession(target, (product,), volume)
        layout = session.layout
        require_target(product, volume.mount)
        session.prepare(product)
        absent(*layout.files, layout.docs)
        with scenario("install the signed RC2 and run its Intel slice"):
            session.installer(product)
            verify_install(product, product, layout)
            version = run(["/usr/bin/arch", "-x86_64", layout.binary, "--version"], env=SYSTEM).strip()
            require(version == f"clisati version {inputs.RC2} (SHA {inputs.RC2_SHA})", "wrong native RC2 version")
            print(f"OK native Intel execution: {version}", flush=True)
        with scenario("remove the exact RC2 payload and receipt"):
            verify_install(product, product, layout)
            for path in layout.files:
                session.root("/bin/rm", path)
            absent(*layout.files)
            session.root(*layout.pkgutil, "--forget", IDENTIFIER)
            no_receipt(layout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "qualify"))
    args = parser.parse_args()
    work, target = runner()
    rc2 = os.getenv("GITHUB_JOB") == "pkg_rc2_intel"
    if args.phase == "fetch":
        if rc2:
            inputs.fetch_rc2(work)
        else:
            inputs.fetch(work, target)
        return
    require(not os.getenv("GH_TOKEN") and not os.getenv("GITHUB_TOKEN"), "unexpected token")
    if rc2:
        signal.signal(signal.SIGTERM, interrupt)
        topology()
        boot_unchanged()
        try:
            qualify_rc2(work, target)
        finally:
            boot_unchanged()
        print("OK isolated APFS RC2 cycle; startup payload and receipts absent", flush=True)
        return
    with scenario("verify historical Apple package"):
        signed = inputs.historical(work / "apple")
    with scenario("verify Snapshot and build five guarded recipes"):
        packages = inputs.recipes(work, ROOT.parent / "snapshot")
    signal.signal(signal.SIGTERM, interrupt)
    topology()
    boot_unchanged()
    try:
        with isolated_volume(boot_unchanged) as volume:
            Campaign(work, target, packages, signed, volume).qualify(signed)
    finally:
        boot_unchanged()
    print("OK isolated APFS cycle only, startup payload and receipts absent", flush=True)


if __name__ == "__main__":
    main()
