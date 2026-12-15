"""Create one disposable APFS disk image for the authorized macOS Installer job."""

import errno
import json
import os
import plistlib
import re
import stat
import subprocess
import sys
import time
import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

from installation_reference import REPOSITORY, REPOSITORY_ID, check_checkout
from qualify import verify_native
from snapshot import ROOT, require, snapshot_version

REF = "refs/heads/build/p53-installation"
RC2_REF = "refs/heads/codex/p5-finalisation-pkg"
JOB_REFS = {"pkg": REF, "pkg_rc2_intel": RC2_REF}
ARCH = {"darwin_arm64": "ARM64", "darwin_amd64": "X64"}
SYSTEM = {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "LC_ALL": "C"}
HDI = "/usr/bin/hdiutil"
DISK = "/usr/sbin/diskutil"
DETACH_RETRY_DELAYS = (1, 2, 4, 8, 15, 30)


def authorize(env, event, target):
    sha = env.get("GITHUB_SHA")
    snapshot_version(sha or "")
    job = env.get("GITHUB_JOB")
    ref = JOB_REFS.get(job)
    require(target in ARCH and env.get("P53_TARGET") == target
            and ref is not None and (job != "pkg_rc2_intel" or target == "darwin_amd64")
            and env.get("RUNNER_ENVIRONMENT") == "github-hosted" and env.get("RUNNER_OS") == "macOS"
            and env.get("RUNNER_ARCH") == ARCH[target] and env.get("GITHUB_ACTIONS") == "true"
            and job == env.get("CAMPAIGN")
            and env.get("GITHUB_EVENT_NAME") == "push" and env.get("GITHUB_RUN_ATTEMPT") == "1"
            and env.get("GITHUB_REF") == event["ref"] == ref
            and env.get("GITHUB_REPOSITORY") == event["repository"]["full_name"] == REPOSITORY
            and env.get("GITHUB_REPOSITORY_ID") == str(event["repository"]["id"]) == str(REPOSITORY_ID)
            and event["repository"]["fork"] is False and event["deleted"] is False and event["forced"] is False
            and env.get("GITHUB_WORKFLOW_REF") == f"{REPOSITORY}/.github/workflows/installation-qualification.yml@{ref}"
            and env.get("GITHUB_WORKFLOW_SHA") == env.get("APPROVED_SHA") == event["after"] == sha,
            "unauthorized Installer campaign")


def runner():
    target = os.getenv("P53_TARGET")
    require(sys.platform == "darwin" and os.getuid() != 0 and os.geteuid() != 0
            and os.getenv("RUNNER_ENVIRONMENT") == "github-hosted" and os.getenv("GITHUB_JOB") in JOB_REFS,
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


def plist(*args):
    return plistlib.loads(subprocess.check_output(args, timeout=45, env=SYSTEM))


def attached(image):
    # Read only the record for this exact private image, never choose a disk by ordinal or label.
    matches = [item for item in plist(HDI, "info", "-plist")["images"]
               if item.get("image-path") == str(image)]
    require(len(matches) <= 1, "ambiguous disk image identity")
    return matches[0]["system-entities"] if matches else None


def backing(entities, existing):
    require(entities, "image not attached")
    disks = [entry["dev-entry"] for entry in entities
             if entry.get("content-hint") == "GUID_partition_scheme"]
    require(len(disks) == 1 and re.fullmatch(r"/dev/disk[0-9]+", disks[0])
            and disks[0] not in existing, "ambiguous or pre-existing image backing device")
    return disks[0]


def validate_apfs(info, containers, mount, disk, existing):
    require(mount.parent == Path("/Volumes") and re.fullmatch(r"Clisati-[0-9a-f]{24}", mount.name),
            "unexpected mount path")
    require(info.get("MountPoint") == str(mount) and info.get("VolumeName") == mount.name
            and info.get("FilesystemType") == "apfs" and info.get("GlobalPermissionsEnabled") is True
            and info.get("Writable") is True and info.get("WritableVolume") is True, "wrong mount, filesystem, write access or ownership enforcement")
    device = info["DeviceIdentifier"]
    require(re.fullmatch(r"disk[0-9]+s[0-9]+", device) and f"/dev/{device}" not in existing
            and info["DeviceNode"] == f"/dev/{device}", "wrong APFS volume device")
    container = device.rsplit("s", 1)[0]
    require(info.get("APFSContainerReference", container) == container, "conflicting APFS container reference")
    require(f"/dev/{container}" not in existing, "pre-existing APFS container")
    matches = [item for item in containers if item["ContainerReference"] == container]
    require(len(matches) == 1, "missing or ambiguous APFS container")
    stores = matches[0]["PhysicalStores"]
    volumes = matches[0]["Volumes"]
    require(len(stores) == 1 and re.fullmatch(re.escape(disk) + r"s[0-9]+", "/dev/" + stores[0]["DeviceIdentifier"])
            and len(volumes) == 1 and volumes[0]["DeviceIdentifier"] == device
            and volumes[0]["APFSVolumeUUID"] == info["VolumeUUID"], "APFS volume is not the isolated image")
    return device, uuid.UUID(info["VolumeUUID"])


def identity(mount, disk, existing):
    info = plist(DISK, "info", "-plist", mount)
    containers = plist(DISK, "apfs", "list", "-plist")["Containers"]
    return validate_apfs(info, containers, mount, disk, existing)


def check_path(mount, dev, path, *, missing=False, link=False):
    require(path.is_absolute() and mount in path.parents and ".." not in path.parts,
            f"path outside qualification volume: {path}")
    cursor = mount
    for part in path.relative_to(mount).parts:
        cursor /= part
        try:
            item = cursor.lstat()
        except FileNotFoundError:
            if missing:
                return
            raise
        require(item.st_dev == dev, f"foreign device: {cursor}")
        if cursor != path:
            require(stat.S_ISDIR(item.st_mode), f"redirected parent: {cursor}")
        else:
            require(stat.S_ISREG(item.st_mode) or stat.S_ISDIR(item.st_mode)
                    or (link and stat.S_ISLNK(item.st_mode)), f"unexpected path type: {path}")


@dataclass(frozen=True)
class Volume:
    mount: Path
    image: Path
    existing: frozenset
    disk: str
    device: str
    volume_uuid: uuid.UUID
    dev: int
    original: os.stat_result

    def verified_root(self):
        check_image(self.image, self.original)
        require(backing(attached(self.image), self.existing) == self.disk
                and identity(self.mount, self.disk, self.existing) == (self.device, self.volume_uuid),
                "disk identity changed")
        item = self.mount.lstat()
        require(stat.S_ISDIR(item.st_mode) and self.mount.resolve(strict=True) == self.mount
                and item.st_dev == self.dev != self.mount.parent.stat().st_dev
                and self.dev != Path("/").stat().st_dev, "missing APFS device boundary")
        return item

    def check(self):
        item = self.verified_root()
        require(item.st_uid == item.st_gid == 0 and stat.S_IMODE(item.st_mode) == 0o755,
                "expected root:wheel 0755 on the APFS image")

    def contains(self, path, **options):
        check_path(self.mount, self.dev, path, **options)


def check_image(image, original):
    current = image.lstat()
    require(stat.S_ISREG(current.st_mode) and current.st_uid == os.getuid() and current.st_nlink == 1
            and os.path.samestat(current, original), "image file replaced")


def initialize_root(volume, check_startup):
    # Check the effective metadata at first attach, even when create accepted all options.
    item = volume.verified_root()
    mode = stat.S_IMODE(item.st_mode)
    print(f"APFS initial root uid={item.st_uid} gid={item.st_gid} mode={mode:04o}", flush=True)
    if (item.st_uid, item.st_gid, mode) == (0, 0, 0o755):
        return
    work, _ = runner()
    mount = volume.mount
    require(volume.image == work.resolve(strict=True) / f"{mount.name}.dmg"
            and not os.getenv("GH_TOKEN") and not os.getenv("GITHUB_TOKEN")
            and item.st_uid in (0, os.getuid()), "unexpected APFS initialization context")
    # Pin the new mount during initialization. Never repair an ACL or change its parent.
    fd = os.open(mount, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for path in (mount.parent, mount):
            listing = subprocess.check_output(["/bin/ls", "-ldebn", path], env=SYSTEM).splitlines()
            require(len(listing) == 1 and listing[0].startswith(b"d") and listing[0][10:11] in (b" ", b"@"),
                    f"unexpected ACL at {path}")
        parent = mount.parent.lstat()
        require(parent.st_uid == 0 and not parent.st_mode & 0o022, "unsafe mount parent")
        for needed, tool, value in ((item.st_uid != 0 or item.st_gid != 0, "/usr/sbin/chown", "0:0"),
                                    (mode != 0o755, "/bin/chmod", "0755")):
            if needed:
                require(os.path.samestat(os.fstat(fd), volume.verified_root()), "APFS mount changed")
                try:
                    subprocess.run(["/usr/bin/sudo", "-n", tool, value, mount], env=SYSTEM, check=True, timeout=15)
                finally:
                    check_startup()
    finally:
        os.close(fd)


def cleanup(image, original, existing, disk):
    # Also recover an attach that failed after registering the image.
    mount = Path("/Volumes") / image.stem
    delays = iter(DETACH_RETRY_DELAYS)
    detach_accepted = False
    while True:
        check_image(image, original)
        entities = attached(image)
        if entities is None and not os.path.lexists(mount):
            break
        if entities is not None:
            current = backing(entities, existing)
            require(disk is None or disk == current, "refusing to detach a different disk")
            disk = current
            if not detach_accepted:
                result = subprocess.run([HDI, "detach", disk], env=SYSTEM, timeout=45, check=False,
                                        capture_output=True, text=True, errors="replace")
                if result.returncode == 0:
                    # Check for disappearance immediately, then wait for Disk Arbitration if needed.
                    detach_accepted = True
                    continue
                detail = result.stderr.strip()
                require(result.returncode == errno.EBUSY or "Resource busy" in detail,
                        f"detach {disk} failed ({result.returncode}): {detail}; preserving the image")
                print(f"APFS detach busy for {disk} (exit {result.returncode}): {detail}", flush=True)
        delay = next(delays, None)
        if delay is None:
            break
        time.sleep(delay)
    require(attached(image) is None, "image still attached, preserving its file")
    require(not os.path.lexists(mount), "image mount point survived detach")
    check_image(image, original)
    image.unlink()
    print("OK detached and removed the private APFS image", flush=True)


@contextmanager
def isolated_volume(check_startup):
    work, _ = runner()
    require(not os.getenv("GH_TOKEN") and not os.getenv("GITHUB_TOKEN"), "unexpected token")
    name = "Clisati-" + uuid.uuid4().hex[:24]
    image = work.resolve(strict=True) / f"{name}.dmg"
    mount = Path("/Volumes") / name
    require(not os.path.lexists(image) and not os.path.lexists(mount), "occupied image or mount point")
    # -type UDIF creates a blank writable image. -format requires a source.
    existing = frozenset(str(item) for item in Path("/dev").glob("disk*"))
    disk = original = None
    try:
        subprocess.run([HDI, "create", "-size", "512m", "-layout", "GPTSPUD", "-fs", "APFS",
                        "-volname", name, "-uid", "0", "-gid", "0", "-mode", "0755", "-type", "UDIF", image],
                       check=True, env=SYSTEM, timeout=90)
        original = image.lstat()
        check_image(image, original)
        # Let Disk Arbitration create the mount point under /Volumes. A suffix or alternate path fails closed.
        entities = plist(HDI, "attach", "-plist", "-owners", "on", "-noautoopen", image)["system-entities"]
        disk = backing(entities, existing)
        mounts = [row for row in entities if row.get("mount-point")]
        require(len(mounts) == 1 and mounts[0]["mount-point"] == str(mount), "unexpected image mount points")
        device, volume_uuid = identity(mount, disk, existing)
        require(mounts[0]["dev-entry"] == "/dev/" + device, "attachment and diskutil disagree")
        volume = Volume(mount, image, existing, disk, device, volume_uuid, mount.lstat().st_dev, original)
        initialize_root(volume, check_startup)
        volume.check()
        print(f"OK private APFS {mount}, backing {disk}, {device}, UUID {volume_uuid}, "
              f"st_dev={volume.dev}, owners enabled, root:wheel 0755", flush=True)
        yield volume
    finally:
        if original is not None or os.path.lexists(image):
            cleanup(image, original or image.lstat(), existing, disk)
