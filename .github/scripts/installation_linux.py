"""Exercise the installed Linux AMD64 channels against the verified Snapshot."""

import argparse
import os
from pathlib import Path
import platform

from installation_channels import qualify_installation
from installation_reference import SOURCE_SHA, TARGET
from qualify import verify_native
from snapshot import require


PREFIX = Path("/home/linuxbrew/.linuxbrew")
PSEUDO_VERSION = "v0.0.0-20261213165944-1fa05f11b065"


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
    qualify_installation(args.work, args.go_version, target=TARGET, prefix=PREFIX, cask_source_sha=SOURCE_SHA,
                         go_source_sha=SOURCE_SHA, pseudo_version=PSEUDO_VERSION)


if __name__ == "__main__":
    main()
