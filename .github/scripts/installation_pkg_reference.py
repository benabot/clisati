"""Pinned inputs for the Installer campaign. No signing or privileged operations."""

import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

import apple_ci
import installation_macos as apple
import installation_reference as reference
from snapshot import (
    ROOT,
    TARGETS,
    archive_name,
    checksums,
    extract,
    require,
    snapshot_version,
    verify_binary,
)

SHA = "c832a94e745480173de7a5563804c355b61c1c98"
VERSION = snapshot_version(SHA)
RUN = 49155883420
ARTIFACT = 16694006388
ZIP = "b0246974c978fc0139a30192d78cf476708686bbc03f72ec65e385ef9b6c637f"
INVOCATION = f"https://github.com/{reference.REPOSITORY}/actions/runs/{RUN}/attempts/1"
DARWIN = {
    "darwin_arm64": "d2ed60ad4d6705ae990cfd7caf4321e6a7e5ffb49539f1591b889d4aa1c981ef",
    "darwin_amd64": "055603f6837ff21513c39051e3eef34a7aa84cf49c5d49c192ca9566a3504d5d",
}
SIGNED = apple_ci.names(apple.VERSION, True)[-1]
INSTALLER_LEAF = "7B70035548273A5DB51A7DD6EC30209ABA7B67B1"
VERSIONS = {
    VERSION: "0.0.0", "v1.0.0-rc.1": "1.0.1", "v1.0.0": "1.0.999",
    "v1.0.1-rc.1": "1.0.1001", "v1.0.1": "1.0.1999",
}
FILES = ("bin/clisati", "share/doc/clisati/LICENSE", "share/doc/clisati/THIRD_PARTY_NOTICES.md")


@dataclass(frozen=True)
class Product:
    path: Path
    version: str
    sha: str
    checksum: str
    bom: tuple
    contents: tuple


def fetch(work, target):
    history = work / "apple"
    history.mkdir()
    apple.fetch(history, target)
    reference.download_bundle(history / "pkg.jsonl", apple.DIGESTS[SIGNED])

    run = reference.api(f"actions/runs/{RUN}")
    artifact = reference.api(f"actions/artifacts/{ARTIFACT}")
    reference.matches(run, {"id": RUN, "path": reference.WORKFLOW, "event": "push", "status": "completed",
                                "conclusion": "success", "head_sha": SHA, "head_branch": "dev", "run_attempt": 1}, "Snapshot")
    reference.check_artifact_source(run, artifact, RUN, ARTIFACT, SHA)
    reference.matches(artifact, {"id": ARTIFACT, "name": "clisati-snapshot-1", "digest": f"sha256:{ZIP}"}, "Snapshot")
    print(f"OK {INVOCATION}, artifact {ARTIFACT}, expires {artifact['expires_at']}", flush=True)
    reference.download_zip(work / "snapshot.zip", ARTIFACT)
    for name, digest in DARWIN.items():
        reference.download_bundle(work / f"{name}.jsonl", digest)


def check_minimum(binary):
    for cpu in apple_ci.ARCHS.values():
        output = subprocess.check_output(["xcrun", "vtool", "-arch", cpu, "-show-build", binary], text=True)
        require(re.findall(r"^\s*minos (\S+)", output, re.MULTILINE) == ["13.0"]
                and re.search(r"^\s*platform MACOS$", output, re.MULTILINE), f"unexpected macOS minimum for {cpu}")
        print(f"OK {binary.name} {cpu} minos 13.0", flush=True)


def bom_rows(path):
    return tuple(sorted(subprocess.check_output(["/usr/bin/lsbom", "-p", "fmugsc", path], text=True).splitlines()))


def check_distribution(distribution):
    # The documented default without <domains> enables non-system volumes.
    options = distribution.find("options")
    domains = distribution.findall("domains")
    require(options is not None and options.get("rootVolumeOnly", "false") == "false"
            and (not domains or (len(domains) == 1 and domains[0].get("enable_anywhere") == "true")),
            "Distribution does not authorize an arbitrary volume")
    require(set(options.attrib["hostArchitectures"].split(",")) == {"arm64", "x86_64"}, "wrong Installer targets")
    print("OK Distribution permits non-system volumes, subject to Installer -volinfo", flush=True)


def product(path, root, version, sha, expected):
    check_distribution(ET.parse(root / "Distribution").getroot())
    component = root / "component.pkg"
    contents = tuple((component / "Payload" / name).read_bytes() for name in FILES)
    require(contents == tuple(item.read_bytes() for item in expected), "payload bytes differ from reference")
    return Product(path, version, sha, apple_ci.digest(path), bom_rows(component / "Bom"), contents)


def quarantine(path):
    attrs = subprocess.check_output(["/usr/bin/xattr", path], text=True).splitlines()
    print(f"{path} quarantine present: {'com.apple.quarantine' in attrs}", flush=True)


def historical(history):
    directory = history / "archives"
    apple.check_manifest(directory)
    pkg = directory / SIGNED
    reference.verify_attestation(pkg, apple.DIGESTS[SIGNED], history / "pkg.jsonl",
                                 apple.WORKFLOW, apple.APPLE_SHA, apple.INVOCATION)
    tickets = json.loads((directory / "tickets.json").read_text())["pkg"]
    reference.matches(tickets, {"uuid": "8359ce0d-9325-4b29-8162-cbbe02da2add", "status": "Accepted", "issues": 0},
                      "PKG notarization")
    quarantine(pkg)
    universal = apple_ci.verify_package(pkg, INSTALLER_LEAF, apple.IDENTITY[1], history)
    apple_ci.verify_code(universal, list(apple_ci.ARCHS.values()), tickets, identity=apple.IDENTITY)
    check_minimum(universal)
    print(f"OK historical PKG, stapled ticket {tickets['uuid']}, Gatekeeper install", flush=True)
    return product(pkg, history / "inspection", "0.0.0", apple.APPLE_SHA,
                   [universal, ROOT / "LICENSE", ROOT / "THIRD_PARTY_NOTICES.md"])


def recipes(work, source):
    reference.check_checkout(source, SHA)
    archives = work / "archives"
    reference.extract_zip(work / "snapshot.zip", ZIP, archives,
                          {"checksums.txt", *(archive_name(VERSION, target) for target in TARGETS)})
    print(f"OK Snapshot ZIP sha256:{ZIP}", flush=True)
    sums = checksums(archives, VERSION)
    binaries = []
    for target, digest in DARWIN.items():
        name = archive_name(VERSION, target)
        require(sums[name] == digest == apple_ci.digest(archives / name), f"wrong source archive: {name}")
        reference.verify_attestation(archives / name, digest, work / f"{target}.jsonl",
                                     reference.WORKFLOW, SHA, INVOCATION)
        dest = work / target
        dest.mkdir()
        binary = extract(archives, name, digest, dest, source_root=source)
        verify_binary(binary, target, SHA, False, apple.GO_VERSION, source_root=source)
        binaries.append(binary)

    universal = work / "universal/clisati"
    universal.parent.mkdir()
    subprocess.run(["lipo", "-create", *binaries, "-output", universal], check=True)
    check_minimum(universal)
    for target, binary in zip(DARWIN, binaries, strict=True):
        cpu = apple_ci.ARCHS[target.split("_")[1]]
        thin = work / cpu
        subprocess.run(["lipo", universal, "-thin", cpu, "-output", thin], check=True)
        require(thin.read_bytes() == binary.read_bytes(), "universal slice changed")
    notices = [source / name for name in ("LICENSE", "THIRD_PARTY_NOTICES.md")]
    for item in notices:
        shutil.copyfile(item, work / item.name)
    packages = {}
    for label, version in VERSIONS.items():
        path = Path(subprocess.check_output(["/bin/bash", ROOT / "scripts/apple-package.sh",
                                             "--recipe", work, label], text=True).strip())
        root = path.parent / "inspection"
        subprocess.run(["/usr/sbin/pkgutil", "--expand-full", path, root], check=True)
        rows = bom_rows(root / "component.pkg/Bom")
        subprocess.run([sys.executable, "-I", "-B", ROOT / "scripts/apple-payload.py", root, version, "--guarded"],
                       input="\n".join(rows) + "\n", text=True, check=True)
        packages[version] = product(path, root, version, SHA, [universal, *notices])
        print(f"OK unsigned recipe {label} -> {version}, SHA-256 {packages[version].checksum}", flush=True)
    return packages
