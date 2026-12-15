"""Verify the Apple snapshot before signing, after signing and on both native runners."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import xml.etree.ElementTree as ET

import qualify
from release_guard import category, github_checkout, github_context, installer_version
from snapshot import ROOT, archive_name, extract, require, snapshot_version, verify_binary


ARCHS = {"arm64": "arm64", "amd64": "x86_64"}
VERIFY = ["/bin/bash", "scripts/apple-verify.sh"]
G2 = "f16cd3c54c7f83cea4bf1a3e6a0819c8aaa8e4a1528fd144715f350643d2df3a"


def digest(path):
    require(path.is_file() and not path.is_symlink(), "expected a regular file")
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Authenticated against the release workflow's Sigstore bundle, see docs/RELEASE.md.
GORELEASER_SHA256 = "73322553fcadde34cb79b8f889d97f08065d9eb33d54aa99a14500fd3c3def02"
GORELEASER_URL = "https://github.com/goreleaser/goreleaser/releases/download/v2.20.6/goreleaser_Linux_x86_64.tar.gz"


def install_goreleaser(temp):
    require(re.fullmatch("[a-f0-9]{64}", GORELEASER_SHA256), "missing GoReleaser digest")
    tools = temp / "apple-tools"
    tools.mkdir(mode=0o700)
    archive = tools / "release.tar.gz"
    subprocess.run(["/usr/bin/curl", "-qfsSL", "--proto", "=https", "--max-time", "120",
                    "--output", archive, GORELEASER_URL], check=True)
    require(digest(archive) == GORELEASER_SHA256, "unverified GoReleaser archive")
    binary = tools / "goreleaser"
    with tarfile.open(archive, "r:gz") as tar:
        member = tar.getmember("goreleaser")
        require(member.isfile(), "invalid GoReleaser executable")
        with tar.extractfile(member) as content:
            binary.write_bytes(content.read())
    binary.chmod(0o700)
    version = subprocess.check_output([binary, "--version"], text=True)
    require(re.search(r"^GitVersion:[ \t]+2\.20\.6[ \t]*$", version, re.M), "wrong GoReleaser version")


def authorize(env, event, head, tip, protected=False):
    sha = env["GITHUB_SHA"]
    snapshot_version(sha)
    require(env.get("GITHUB_WORKFLOW_REF") == "benabot/clisati/.github/workflows/apple-distribution.yml@refs/heads/dev"
            and env.get("GITHUB_WORKFLOW_SHA") == sha, "unexpected workflow")
    mode = env.get("MODE")
    require(mode in ("prevalidate", "sign") and env.get("GITHUB_JOB") == (mode if protected else "build"),
            "invalid Apple mode or job")
    require(env["GITHUB_REPOSITORY"] == event["repository"]["full_name"] == "benabot/clisati"
            and event["repository"]["fork"] is False and env["GITHUB_EVENT_NAME"] == "push"
            and env["GITHUB_REF"] == event["ref"] == "refs/heads/dev"
            and env["GITHUB_REF_PROTECTED"] == "true" and env["GITHUB_RUN_ATTEMPT"] == "1"
            and not event["deleted"] and not event["forced"], "unauthorized push")
    require(env.get("APPROVED") == sha == event["after"] == head == tip, "unauthorized SHA")
    if protected:
        require(env.get("CONFIRMED") == sha and env["RUNNER_ENVIRONMENT"] == "github-hosted",
                "missing environment confirmation or wrong runner")


def guard(protected):
    if os.environ["GITHUB_REF"].startswith("refs/tags/"):
        _, sha = github_checkout()
        if protected:
            require(os.environ.get("MODE") == "sign" and os.environ["GITHUB_JOB"] == "sign"
                    and os.environ["GITHUB_RUN_ATTEMPT"] == "1"
                    and os.environ.get("APPROVED") == os.environ.get("CONFIRMED") == sha,
                    "missing exact release signing authorization")
        else:
            require(os.environ["GITHUB_JOB"] == "build", "unexpected release build job")
        return
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    require(not subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"]),
            "dirty checkout")
    tip = subprocess.check_output(["git", "ls-remote", "--exit-code", "https://github.com/benabot/clisati.git",
                                   "refs/heads/dev"], text=True, timeout=30).split()[0]
    authorize(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()), head, tip, protected)


def identities():
    app = os.environ["APPLE_APPLICATION_CERT_SHA1"]
    installer = os.environ["APPLE_INSTALLER_CERT_SHA1"]
    team = os.environ["APPLE_TEAM_ID"]
    require(app != installer and all(re.fullmatch("[0-9A-F]{40}", value) for value in (app, installer))
            and re.fullmatch("[A-Z0-9]{10}", team), "invalid public identity configuration")
    return app, installer, team


def names(version, signed):
    archives = [archive_name(version, "darwin_" + arch) for arch in ARCHS]
    return archives + ([f"clisati_{version}_darwin_universal.pkg"] if signed else [])


def manifest(directory, version, signed):
    files = names(version, signed)
    expected = set(files)
    if signed:
        expected.update(("checksums.txt", "tickets.json"))
    require({p.name for p in directory.iterdir()} == expected, "wrong file set or revision")
    sums = {name: digest(directory / name) for name in files}
    if signed:
        lines = (directory / "checksums.txt").read_text().splitlines()
        require(sorted(lines) == sorted(f"{sha}  {name}" for name, sha in sums.items()), "bad final checksums")
        sums["tickets.json"] = digest(directory / "tickets.json")
        sums["checksums.txt"] = digest(directory / "checksums.txt")
    return sums


def fingerprint(sums):
    return hashlib.sha256(json.dumps(sums, sort_keys=True).encode()).hexdigest()


def check_transfer(directory, version, signed, *, expected=None):
    sums = manifest(directory, version, signed)
    require(fingerprint(sums) == (expected if expected is not None else os.environ["EXPECTED"]),
            "artifact differs from producing job")
    return sums


def prepare(temp, sha, version):
    guard(True)
    identities()
    key = os.getenv("APPLE_NOTARY_KEY_ID", "")
    issuer = os.getenv("APPLE_NOTARY_ISSUER_ID", "")
    if os.environ["MODE"] == "sign" or key or issuer:
        require(re.fullmatch("[A-Z0-9]{10,64}", key)
                and re.fullmatch(r"[0-9a-fA-F]{8}(-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}", issuer),
                "invalid notary configuration")
    work = temp / "apple"
    work.mkdir(mode=0o700)
    incoming = temp / "unsigned"
    sums = check_transfer(incoming, version, False)
    for arch, suffix in (("arm64", "v8.0"), ("amd64", "v1")):
        target = "darwin_" + arch
        name = archive_name(version, target)
        dest = work / "build" / f"clisati_{target}_{suffix}"
        dest.mkdir(parents=True)
        binary = extract(incoming, name, sums[name], dest)
        verify_binary(binary, target, sha, False, "1.27.5")
    (work / "version").write_text(version + "\n")
    cert = work / "g2.cer"
    subprocess.run(["/usr/bin/curl", "-qfsS", "--max-time", "30", "--output", cert,
                    "https://www.apple.com/certificateauthority/DeveloperIDG2CA.cer"], check=True)
    require(digest(cert) == G2, "wrong Developer ID G2 intermediate")
    guard(True)  # Refresh the authorized remote ref immediately before signing.


def verify_code(binary, cpus, tickets, *, identity=None):
    if identity is None:
        app, _, team = identities()
    else:
        app, team = identity
    subprocess.run([*VERIFY, "binary", binary, app, team, *cpus], check=True)
    subprocess.run(["codesign", "--verify", "--strict", "--all-architectures",
                    "--check-notarization", binary], check=True)
    for cpu in cpus:
        info = subprocess.run(["codesign", "--display", "--arch", cpu, "--verbose=4", binary],
                              check=True, capture_output=True, text=True).stderr
        require(digest(binary) == tickets[cpu]["binary"]
                and "CDHash=" + tickets[cpu]["cdhash"] in info.splitlines(), "ticket mismatch")


def verify_package(pkg, installer, team, root, version="0.0.0"):
    subprocess.run([*VERIFY, "package", pkg, installer, team, root, version], check=True)
    subprocess.run(["xcrun", "stapler", "validate", pkg], check=True)
    assessment = subprocess.run(["spctl", "--assess", "--type", "install", "--ignore-cache",
                                 "--no-cache", "--verbose=4", pkg], capture_output=True, text=True, check=True)
    require("source=Notarized Developer ID" in assessment.stderr, "unexpected Gatekeeper assessment")
    return root / "inspection/component.pkg/Payload/bin/clisati"


def native(directory, sha, version, target, root):
    require(target in ("darwin_arm64", "darwin_amd64"), "invalid target")
    qualify.verify_native(target)
    sums = check_transfer(directory, version, True)
    tickets = json.loads((directory / "tickets.json").read_text())
    for item in (tickets["zip"], tickets["pkg"]):
        require(item["status"] == "Accepted" and item["issues"] == 0, "notarization not accepted")
    name = archive_name(version, target)
    binary = extract(directory, name, sums[name], root)
    verify_binary(binary, target, sha, False, "1.27.5")
    verify_code(binary, [ARCHS[target.split("_")[1]]], tickets["zip"])
    _, installer, team = identities()
    pkg = directory / names(version, True)[-1]
    if version.startswith("v"):
        universal = verify_package(pkg, installer, team, root, installer_version(version))
        if category(version) == "stable":
            distribution = ET.parse(root / "inspection/Distribution")
            require([node.text for node in distribution.findall("title")] == ["Clisati"],
                    "unexpected stable Installer title")
        for arch, cpu in ARCHS.items():
            thin = root / f"pkg-{arch}"
            subprocess.run(["lipo", universal, "-thin", cpu, "-output", thin], check=True)
            verify_binary(thin, "darwin_" + arch, sha, False, "1.27.5")
    else:
        universal = verify_package(pkg, installer, team, root)
    verify_code(universal, list(ARCHS.values()), tickets["pkg"])
    for program in (binary, universal):
        qualify.offline(program, version, sha)
    shells = root / "shells"
    shells.mkdir()
    qualify.check_shells(binary, version, sha, shells)


def main(action):
    sha = os.environ["GITHUB_SHA"]
    version = snapshot_version(sha)
    if os.environ["GITHUB_REF"].startswith("refs/tags/"):
        version, _ = github_context(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()))
    temp = Path(os.environ["RUNNER_TEMP"])
    if action == "guard":
        guard(False)
    elif action == "install":
        guard(False)
        install_goreleaser(temp)
    elif action == "recheck":
        guard(True)
    elif action == "prepare":
        prepare(temp, sha, version)
    elif action == "qualify":
        with tempfile.TemporaryDirectory() as root:
            native(temp / "final", sha, version, os.environ["TARGET"], Path(root))
    elif action in ("unsigned", "signed"):
        signed = action == "signed"
        directory = temp / ("apple/final" if signed else "unsigned")
        sums = manifest(directory, version, signed)
        print(json.dumps(sums, indent=2))
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            if not signed:
                guard(False)
                print("mode=" + os.environ["MODE"], file=out)
            print("fingerprint=" + fingerprint(sums), file=out)
    else:
        sys.exit("Unknown Apple CI operation")


if __name__ == "__main__":
    main(sys.argv[1])
