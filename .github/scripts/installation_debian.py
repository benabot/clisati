"""Inspect P5.4 packages and exercise the native APT/dpkg lifecycle."""

import argparse
import hashlib
import io
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile

from debian_package import ARCHES, CONFIG, DOCUMENTS, GO_VERSION, RECIPES, SHA, VERSION, copyright_bytes, package_name
from installation_reference import digest
from qualify import run, smoke, verify_native
from release_ci import check_manifest, deb_name
from release_guard import debian_version
from snapshot import ROOT, archive_name, checksums, extract, require, verify_binary


BINARY = Path("/usr/bin/clisati")
DOC = Path("/usr/share/doc/clisati")
PAYLOAD = {BINARY: 0o755, **{DOC / name: 0o644 for name in DOCUMENTS}}
DIRECTORIES = {Path("/usr"), BINARY.parent, Path("/usr/share"), DOC.parent, DOC}
# Let APT acquire the local file URI while the network namespace prevents remote acquisition.
APT = ("sudo", "-n", "unshare", "--net", "--", "/usr/bin/apt-get", "-y")
DPKG = ("sudo", "-n", "/usr/bin/dpkg")
INSTALL = ("--no-install-recommends", "--no-remove", "install")


def command(*args, expected_error=None, timeout=120):
    env = {"PATH": "/usr/local/go/bin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C.UTF-8",
           "GOTOOLCHAIN": "local"}
    result = subprocess.run(args, env=env, text=True, capture_output=True, timeout=timeout)
    if result.stdout or result.stderr:
        print(result.stdout + result.stderr, end="", flush=True)
    if expected_error:
        require(result.returncode and expected_error in result.stderr, f"expected refusal: {expected_error}")
    else:
        result.check_returncode()
    return result.stdout.strip()


def deb_tar(package, option):
    data = subprocess.check_output(["dpkg-deb", option, package], timeout=30)
    return tarfile.open(fileobj=io.BytesIO(data), mode="r:")


def check_member(member, mode, *, directory=False):
    require((member.isdir() if directory else member.isfile()) and member.mode == mode
            and (member.uid, member.gid) == (0, 0), f"unexpected type, mode or owner: {member.name}")


def inspect(package, expected, version, arch):
    print(f"Inspecting {package.name}, SHA-256 {digest(package)}", flush=True)
    require(command("ar", "t", package).splitlines() == ["debian-binary", "control.tar.gz", "data.tar.gz"]
            and command("ar", "p", package, "debian-binary") == "2.0", "unexpected Debian archive envelope")
    command("dpkg-deb", "--info", package)
    command("dpkg-deb", "--contents", package)
    control = command("dpkg-deb", "--field", package)
    fields = dict(re.findall(r"^([A-Za-z-]+): (.*)$", control, re.M))
    require(fields == {
        "Package": "clisati", "Version": version, "Architecture": arch, "Section": "utils", "Priority": "optional",
        "Maintainer": "Benoît Abot <benoitabot@yahoo.fr>", "Homepage": "https://github.com/benabot/clisati",
        "Installed-Size": str(sum(len(content) for content in expected.values()) // 1024),
        "Description": "Practice terminal commands and keyboard shortcuts",
    }, "unexpected package metadata or relationships")
    with deb_tar(package, "--ctrl-tarfile") as control_tar:
        members = {member.name.removeprefix("./"): member for member in control_tar}
        require(len(control_tar.getmembers()) == 3 and set(members) == {"control", "md5sums", "preinst"},
                "unexpected control archive members")
        for name, member in members.items():
            check_member(member, 0o755 if name == "preinst" else 0o644)
        require(control_tar.extractfile(members["preinst"]).read() == (CONFIG / "preinst").read_bytes(),
                "preinst differs from reviewed source")
        md5sums = control_tar.extractfile(members["md5sums"]).read().decode().splitlines()
        require(sorted(md5sums) == sorted(
            f"{hashlib.md5(content, usedforsecurity=False).hexdigest()}  {path.relative_to('/')}"
            for path, content in expected.items()), "Debian file checksums differ")
    with deb_tar(package, "--fsys-tarfile") as payload:
        members = {Path("/") / member.name.removeprefix("./"): member for member in payload}
        require(len(payload.getmembers()) == len(members) and set(members) == PAYLOAD.keys() | DIRECTORIES,
                "unexpected payload paths or duplicate entry")
        for path, member in members.items():
            check_member(member, PAYLOAD.get(path, 0o755), directory=path in DIRECTORIES)
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        command("dpkg-deb", "--extract", package, root)
        for path, content in expected.items():
            require((root / path.relative_to("/")).read_bytes() == content, f"payload bytes differ: {path}")


def inspect_all(packages, arch):
    reference = packages / f"payload-{arch}"
    expected = {path: (reference / path.name).read_bytes() for path in PAYLOAD}
    require(expected[DOC / "copyright"] == copyright_bytes(reference), "incomplete copyright")
    binary = reference / "clisati"
    verify_binary(binary, f"linux_{arch}", SHA, False, GO_VERSION, source_root=reference)
    command("readelf", "-h", "-l", "-d", binary)
    command(shutil.which("go") or "go", "version", "-m", binary)
    for version in RECIPES:
        inspect(packages / package_name(version, arch), expected, version, arch)
    for ordered in (("1.0.0~rc.1", "1.0.0", "1.0.1~rc.1", "1.0.1"), RECIPES):
        for left, right in zip(ordered, ordered[1:]):
            command("dpkg", "--compare-versions", left, "lt", right)
            print(f"OK dpkg version order: {left} < {right}", flush=True)
    return expected


def package_status():
    result = subprocess.run(["dpkg-query", "-W", "-f=${Status}\t${Version}\t${Architecture}", "clisati"],
                            capture_output=True, text=True, timeout=30)
    require(result.returncode in (0, 1), "could not query the dpkg database")
    return result.stdout.strip()


def absent(*, after_remove=False):
    status = package_status()
    require(not status or status.startswith("unknown ok not-installed\t\t")
            or (after_remove and status.startswith("deinstall ok not-installed\t\t")),
            f"dpkg still records Clisati: {status}")
    require(all(not os.path.lexists(path) for path in (BINARY, DOC)), "Debian destination is occupied")


def installed(version, arch, expected, env, *, label=VERSION, sha=SHA):
    require(package_status() == f"install ok installed\t{version}\t{arch}", "dpkg status differs")
    listed = command("dpkg-query", "--listfiles", "clisati").splitlines()
    require(set(listed) - {"/."} == {str(path) for path in PAYLOAD.keys() | DIRECTORIES},
            "unexpected paths in installed dpkg record")
    for path in PAYLOAD.keys() | {DOC}:
        meta = path.lstat()
        mode = PAYLOAD.get(path, 0o755)
        require((stat.S_ISDIR(meta.st_mode) if path == DOC else stat.S_ISREG(meta.st_mode))
                and (meta.st_uid, meta.st_gid, stat.S_IMODE(meta.st_mode)) == (0, 0, mode),
                f"installed type, owner or mode differs: {path}")
        if path != DOC:
            require(path.read_bytes() == expected[path], f"installed bytes differ: {path}")
    require(run([BINARY, "--version"], env=env).strip() == f"clisati version {label} (SHA {sha})",
            "installed binary version or SHA differs")


def check_native_conflict(work):
    # Exercise unmodified dpkg against a private database and target root.
    root = work / "root"
    admin = root / "var" / "lib" / "dpkg"
    admin.mkdir(parents=True)
    (admin / "status").touch()
    path = root / BINARY.relative_to("/")
    path.parent.mkdir(parents=True)
    path.write_text("unowned file\n")
    plain_dpkg = ("dpkg", f"--root={root}", f"--log={work / 'dpkg.log'}", "--force-not-root", "-i")
    for suffix in ("owner", "claim"):
        name = f"clisati-p54-{suffix}"
        tree = work / name
        meta = tree / "DEBIAN"
        meta.mkdir(parents=True)
        (meta / "control").write_text(f"Package: {name}\nVersion: 1\nArchitecture: all\n"
                                      "Maintainer: Fixture <fixture@example.invalid>\nDescription: P5.4 collision fixture\n")
        binary = tree / BINARY.relative_to("/")
        binary.parent.mkdir(parents=True)
        binary.write_text(name + "\n")
        package = work / f"{name}.deb"
        command("dpkg-deb", "--root-owner-group", "--build", tree, package)
        command(*plain_dpkg, package, expected_error="trying to overwrite" if suffix == "claim" else None)
        require(path.read_text() == "clisati-p54-owner\n", "native dpkg collision behavior differs")
    print("OK bare dpkg replaced an unowned file and refused an existing package owner", flush=True)


def check_unmanaged(package, arch):
    sentinel = b"P5.4 unmanaged fixture\n"
    for link in (False, True):
        require(not os.path.lexists(BINARY), "cannot create collision fixture at occupied path")
        if link:
            command("sudo", "-n", "ln", "-sT", "/dev/null", BINARY)
        else:
            command("sudo", "-n", "/bin/sh", "-c", 'set -C; printf "%s\n" "P5.4 unmanaged fixture" > /usr/bin/clisati')
        try:
            command(*DPKG, "-i", package, expected_error="clisati preinst: refusing to replace /usr/bin/clisati")
        finally:
            if link:
                require(BINARY.is_symlink() and os.readlink(BINARY) == "/dev/null", "collision link was altered")
            else:
                require(not BINARY.is_symlink() and BINARY.is_file() and BINARY.read_bytes() == sentinel,
                        "unmanaged file was altered")
            command("sudo", "-n", "rm", "--", BINARY)
    status = package_status()
    if status:
        require(status == f"install ok not-installed\t\t{arch}", f"unexpected status after preinst refusal: {status}")
        command(*DPKG, "--purge", "clisati")
    absent()
    print("OK installed preinst refused unmanaged regular file and symbolic link", flush=True)


def read_shared(binary, env):
    require("Exercices acquis : 1" in run([binary, "stats"], env=env), f"shared progress is unreadable: {binary}")
    require("Premiers pas Unix" in run([binary, "chapters"], env=env), f"shared preferences are unreadable: {binary}")


def check_path(channels, env):
    for first in channels:
        order = (first, *(binary for binary in channels if binary != first))
        path_env = env | {"PATH": ":".join(str(binary.parent) for binary in order), "LC_ALL": "C.UTF-8"}
        output = run(["/bin/bash", "--noprofile", "--norc", "-c", "type -a clisati && command -v clisati"], env=path_env)
        print(output, end="", flush=True)
        require(output.splitlines() == [*(f"clisati is {binary}" for binary in order), str(first)],
                "PATH resolution differs")


def qualify(packages, work, arch, expected, channels):
    require(os.getuid() != 0 and os.geteuid() != 0, "Clisati qualification must run as an unprivileged user")
    verify_native(f"linux_{arch}")
    distro = platform.freedesktop_os_release()
    expected_os = ("debian", "13") if arch == "arm64" else ("ubuntu", "24.04")
    require((distro["ID"], distro["VERSION_ID"]) == expected_os, "unexpected qualification distribution")
    if arch == "arm64":
        require(platform.node() == "clisati-linux-arm64", "unexpected Debian VM")
    command("getconf", "GNU_LIBC_VERSION")
    command("dpkg", "--version")
    require(command("dpkg", "--print-architecture") == arch, "dpkg architecture differs")
    command("sudo", "-n", "true")
    absent()
    require(not command("dpkg", "--audit"), "qualification requires a clean dpkg state")
    channel_hashes = {binary: digest(binary) for binary in channels}
    if channels:
        require(all(binary.name == "clisati" for binary in channels)
                and len({binary.parent for binary in (*channels, BINARY)}) == len(channels) + 1,
                "coexistence requires distinct Clisati command paths")

    check_native_conflict(work / "native-conflict")
    with tempfile.TemporaryDirectory(prefix="clisati-p54-", dir="/tmp") as temp:
        local = Path(temp)
        local.chmod(0o755)  # APT's _apt account needs to read the local files.
        recipes = tuple(local / package_name(version, arch) for version in RECIPES)
        for deb in recipes:
            original = packages / deb.name
            shutil.copyfile(original, deb)
            deb.chmod(0o644)
            require(digest(deb) == digest(original), "local APT input changed")
        first, *upgrades = recipes
        check_unmanaged(first, arch)
        qualify_lifecycle(work, arch, expected, channels, channel_hashes, first, upgrades)


def qualify_lifecycle(work, arch, expected, channels, channel_hashes, first, upgrades, *,
                      versions=RECIPES, label=VERSION, sha=SHA):
    shared = work / "synthetic-home"
    shared.mkdir()
    try:
        command(*DPKG, "-i", first)
        smoke(BINARY, label, sha, shared)
        data = shared / "data" / "clisati"
        env = {"HOME": str(shared), "XDG_DATA_HOME": str(data.parent), "PATH": "", "NO_COLOR": "1", "TERM": "dumb"}
        json_hashes = {path: digest(path) for path in data.iterdir()}

        def verify_data():
            require({path: digest(path) for path in data.iterdir()} == json_hashes, "synthetic XDG files changed")
            for binary in channels:
                require(digest(binary) == channel_hashes[binary], f"another channel changed: {binary}")
                print(run([binary, "--version"], env=env).strip(), flush=True)
                read_shared(binary, env)

        def check_installed(version):
            installed(version, arch, expected, env, label=label, sha=sha)
            read_shared(BINARY, env)
            verify_data()

        check_installed(versions[0])
        if channels:
            check_path((BINARY, *channels), env)
        subprocess.run([sys.executable, "-B", ROOT / "testdata" / "install_smoke.py", BINARY, label, sha,
                        "--linux-offline"], check=True, timeout=120)
        command(*APT, "--reinstall", *INSTALL, first)
        check_installed(versions[0])
        if upgrades:
            for version, deb in zip(versions[1:], upgrades, strict=True):
                command(*APT, *INSTALL, deb)
                check_installed(version)
            command(*APT, *INSTALL, first, expected_error="--allow-downgrades")
            check_installed(versions[-1])
            command(*APT, "--allow-downgrades", *INSTALL, first)
            check_installed(versions[0])
            command(*DPKG, "-i", upgrades[-1])
            command(*DPKG, "-i", first)
            check_installed(versions[0])
        command(*APT, "remove", "clisati")
        absent(after_remove=True)
        verify_data()
        if channels:
            check_path(channels, env)
        command(*APT, *INSTALL, first)
        check_installed(versions[0])
        command(*APT, "purge", "clisati")
        absent()
        verify_data()
        for path, checksum in sorted(json_hashes.items()):
            print(f"{checksum}  {path}", flush=True)
    finally:
        status = package_status()
        if status and not status.startswith("unknown ok not-installed\t\t"):
            fields = status.split("\t")
            require(len(fields) == 3 and fields[2] == arch and
                    (fields[1] in versions or (not fields[1] and fields[0].endswith(" ok not-installed"))),
                    "refusing to purge a package outside this qualification")
            command(*DPKG, "--purge", "clisati")
    absent()
    print("OK native dpkg/APT lifecycle, offline smoke, and preserved synthetic data", flush=True)


def qualify_release(packages, work, arch, archives, tag, sha, build_manifest, deb_manifest):
    require(os.getenv("RUNNER_ENVIRONMENT") == "github-hosted" and os.geteuid() != 0,
            "tagged dpkg qualification requires a disposable GitHub-hosted runner")
    verify_native(f"linux_{arch}")
    require(command("dpkg", "--print-architecture") == arch and not command("dpkg", "--audit"),
            "qualification requires clean native dpkg state")
    command("sudo", "-n", "true")
    absent()
    require(digest(archives / "checksums.txt") == build_manifest, "qualified GoReleaser manifest differs")
    sums = checksums(archives, tag)
    deb_sums = check_manifest(packages, {deb_name(tag, target) for target in ARCHES}, deb_manifest)
    archive = archive_name(tag, f"linux_{arch}")
    binary = extract(archives, archive, sums[archive], work)
    verify_binary(binary, f"linux_{arch}", sha, False, GO_VERSION)
    expected = {BINARY: binary.read_bytes(), DOC / "copyright": copyright_bytes(ROOT, sha)}
    expected.update({DOC / name: (ROOT / name).read_bytes() for name in DOCUMENTS[1:]})
    version = debian_version(tag)
    stable_tag = tag.split("-rc.", 1)[0]
    rc_tag = tag if tag != stable_tag else f"{stable_tag}-rc.998"
    command("dpkg", "--compare-versions", debian_version(rc_tag), "lt", debian_version(stable_tag))
    print(f"OK dpkg version order: {debian_version(rc_tag)} < {debian_version(stable_tag)}", flush=True)
    name = deb_name(tag, arch)
    inspect(packages / name, expected, version, arch)
    with tempfile.TemporaryDirectory(prefix="clisati-release-deb-", dir="/tmp") as directory:
        local = Path(directory)
        local.chmod(0o755)
        package = local / name
        shutil.copyfile(packages / name, package)
        package.chmod(0o644)
        require(digest(package) == deb_sums[name], "local dpkg input changed")
        check_unmanaged(package, arch)
        qualify_lifecycle(work, arch, expected, (), {}, package, (), versions=(version,), label=tag, sha=sha)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("inspect", "qualify", "release"))
    parser.add_argument("packages", type=Path)
    parser.add_argument("--arch", choices=ARCHES, required=True)
    parser.add_argument("--work", type=Path, help="existing work directory for the native logs and synthetic data")
    parser.add_argument("--other-channel", type=Path, action="append", default=[], help="absolute Clisati command path")
    parser.add_argument("--archives", type=Path)
    parser.add_argument("--tag")
    parser.add_argument("--sha")
    parser.add_argument("--build-manifest")
    parser.add_argument("--deb-manifest")
    args = parser.parse_args()
    packages = args.packages.resolve(strict=True)
    if args.phase == "release":
        require(not args.other_channel and all((args.work, args.archives, args.tag, args.sha,
                                                args.build_manifest, args.deb_manifest)),
                "tagged qualification requires the exact package and build identities")
        qualify_release(packages, args.work.resolve(strict=True), args.arch, args.archives, args.tag, args.sha,
                        args.build_manifest, args.deb_manifest)
        return
    expected = inspect_all(packages, args.arch)
    if args.phase == "qualify":
        require(args.work and all(path.is_absolute() for path in args.other_channel), "native qualification needs --work")
        qualify(packages, args.work.resolve(strict=True), args.arch, expected, tuple(args.other_channel))


if __name__ == "__main__":
    main()
