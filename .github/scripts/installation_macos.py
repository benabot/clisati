"""Verify the historical Apple reference and qualify the native macOS channels."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

import apple_ci
from installation_channels import qualify_installation, report_macho
from installation_reference import (
    REPOSITORY, api, check_artifact_source, check_checkout, download_bundle, download_zip,
    extract_zip, matches, render_recipes, verify_attestation,
)
from qualify import verify_native
from snapshot import archive_name, extract, require, snapshot_version


APPLE_SHA = "1552d65f9cd85cdccf62277415f5f93e013fa970"
GO_SHA = "850aa0803e65a86d7026f3d53b3b4d2bfa4459af"
GO_VERSION = "1.27.5"
PSEUDO_VERSION = "v0.0.0-20261213183327-850aa0803e65"
WORKFLOW = ".github/workflows/apple-distribution.yml"
RUN = 49003911630
ATTEMPT = 1
ARTIFACT = 16630935939
ZIP_DIGEST = "504488e08b1732b68bccc559e49eb04d235ff1a8e5c647d1aa97deb2c614f42f"
INVOCATION = f"https://github.com/{REPOSITORY}/actions/runs/{RUN}/attempts/{ATTEMPT}"
VERSION = snapshot_version(APPLE_SHA)
PREFIXES = {"darwin_arm64": Path("/opt/homebrew"), "darwin_amd64": Path("/usr/local")}
# Public leaf fingerprint and team from the signed reference, independent of the current signing settings.
IDENTITY = ("EF4D1D611D8DE615E15D5481B81DF2BBC3876CD0", "3Q33594A3N")
DIGESTS = {
    archive_name(VERSION, "darwin_arm64"): "1679c0f85bbb29539168e44e39be41276b3fad782041d60c2c774cee780ad7b4",
    archive_name(VERSION, "darwin_amd64"): "21617fdb1b838a0481d9253bfb53dbf3ec341af15b319fffde8297539719ce1b",
    f"clisati_{VERSION}_darwin_universal.pkg": "99ac14e85f43d30aedd4e0b17aa9d1c4b3212ee99b92b9963f4a1c383bc1ccd4",
    "tickets.json": "8593ff0813bbcbd6352d66521f6fd476e363cb0a5434d5bdce6df7f304eece97",
}


def check_manifest(directory):
    actual = apple_ci.manifest(directory, VERSION, signed=True)
    for name, digest in DIGESTS.items():
        require(actual[name] == digest, f"Apple reference checksum differs: {name}")
        print(f"OK Apple reference: {digest}  {name}", flush=True)


def fetch(work, target):
    run = api(f"actions/runs/{RUN}")
    artifact = api(f"actions/artifacts/{ARTIFACT}")
    matches(run, {"id": RUN, "path": WORKFLOW, "event": "push", "status": "completed", "conclusion": "success",
                  "head_sha": APPLE_SHA, "head_branch": "dev", "run_attempt": ATTEMPT}, "Apple run")
    check_artifact_source(run, artifact, RUN, ARTIFACT, APPLE_SHA)
    matches(artifact, {"id": ARTIFACT, "name": f"apple-pending-qualification-{APPLE_SHA}",
                       "digest": f"sha256:{ZIP_DIGEST}"}, "Apple artifact")
    print(f"OK {INVOCATION}, artifact {ARTIFACT}, expires {artifact['expires_at']}", flush=True)
    transfer = work / "apple.zip"
    download_zip(transfer, ARTIFACT)
    archives = work / "archives"
    extract_zip(transfer, ZIP_DIGEST, archives, DIGESTS.keys() | {"checksums.txt"})
    print(f"OK Apple transfer ZIP sha256:{ZIP_DIGEST}", flush=True)
    check_manifest(archives)
    download_bundle(work / "attestations.jsonl", DIGESTS[archive_name(VERSION, target)])


def verify_signed_binary(binary, directory, target):
    tickets = json.loads((directory / "tickets.json").read_text())["zip"]
    require(tickets["status"] == "Accepted" and tickets["issues"] == 0, "Apple notarization not accepted")
    cpu = apple_ci.ARCHS[target.split("_")[1]]
    apple_ci.verify_code(binary, [cpu], tickets, identity=IDENTITY)
    print(f"OK Apple notarization {tickets['uuid']}, {cpu}, CDHash {tickets[cpu]['cdhash']}", flush=True)


def verify(work, target, source_root):
    check_checkout(source_root, APPLE_SHA)
    directory = work / "archives"
    check_manifest(directory)
    name = archive_name(VERSION, target)
    bundle = work / "attestations.jsonl"
    verify_attestation(directory / name, DIGESTS[name], bundle, WORKFLOW, APPLE_SHA, INVOCATION)
    with tempfile.TemporaryDirectory(dir=work) as temp:
        binary = extract(directory, name, DIGESTS[name], Path(temp), source_root=source_root)
        verify_signed_binary(binary, directory, target)
        report_macho(binary)
    render_recipes(work, directory, bundle, target, APPLE_SHA, source_root, GO_VERSION)


def install(work, target):
    require(os.getenv("RUNNER_ENVIRONMENT") == "github-hosted"
            and os.getenv("GITHUB_REPOSITORY") == REPOSITORY
            and os.getenv("GITHUB_JOB") == "macos", "macOS Homebrew recipe requires the GitHub-hosted job")
    require(os.getuid() != 0 and os.geteuid() != 0, "Homebrew must run without root privileges")
    verify_native(target)
    version = subprocess.check_output(["sw_vers", "-productVersion"], text=True).strip()
    require(version.startswith("15."), "expected macOS 15")

    def verify_installed(binary):
        verify_signed_binary(binary, work / "archives", target)
        # Keep the actual attributes in the report without changing them.
        attrs = subprocess.check_output(["/usr/bin/xattr", binary], text=True, timeout=30).splitlines()
        print(f"Installed binary quarantine attribute present: {'com.apple.quarantine' in attrs}", flush=True)

    qualify_installation(work, GO_VERSION, target=target, prefix=PREFIXES[target],
                         cask_source_sha=APPLE_SHA, go_source_sha=GO_SHA, pseudo_version=PSEUDO_VERSION,
                         verify_installed=verify_installed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "verify", "install"))
    parser.add_argument("work", type=Path)
    parser.add_argument("target", choices=PREFIXES)
    parser.add_argument("--source-root", type=Path)
    args = parser.parse_args()
    if args.phase == "fetch":
        fetch(args.work, args.target)
    elif args.phase == "verify":
        require(args.source_root, "verification requires the historical Apple checkout")
        verify(args.work, args.target, args.source_root)
    else:
        install(args.work, args.target)


if __name__ == "__main__":
    main()
