#!/usr/bin/env python3
"""Render a Clisati Cask from individually attested archives."""

import argparse
from contextlib import redirect_stdout
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))
from snapshot import ROOT, TARGETS, archive_name, extract, require, verify_binary


REPOSITORY = "benabot/clisati"
TAG = r"v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(-rc\.[1-9][0-9]*)?"
WORKFLOW = r"[A-Za-z0-9_-]+\.ya?ml"


def channel(version, revision, recipe):
    require(re.fullmatch(r"[a-f0-9]{40}", revision), "expected a full Git SHA")
    if recipe is not None:
        require(recipe > 0 and version == f"0.0.0-snapshot.{revision}", "recipe requires a clean snapshot")
        return "clisati-test", f"{version},{recipe}"
    tag = re.fullmatch(TAG, version)
    require(tag, "expected a stable or release candidate tag")
    return ("clisati-rc" if tag[1] else "clisati"), version[1:]


def regular(path):
    require(stat.S_ISREG(path.lstat().st_mode), f"expected a regular file: {path}")
    return path


def manifest(directory, version, os_name, targets):
    expected = {archive_name(version, target) for target in targets}
    if os_name == "darwin":
        allowed = {archive_name(version, target) for target in TARGETS if target.startswith("darwin_")}
        allowed.add(f"clisati_{version}_darwin_universal.pkg")
    else:
        allowed = {archive_name(version, target) for target in TARGETS}
    sums = {}
    for line in regular(directory / "checksums.txt").read_text().splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  (\S+)", line)
        require(match and match[2] not in sums, f"{directory}: invalid or duplicate checksum")
        sums[match[2]] = match[1]
    require(expected <= sums.keys() <= allowed, f"{directory}: unexpected checksum set")
    archives = {path.name for path in directory.glob("*.tar.gz")}
    require(expected <= archives <= (allowed & sums.keys()), f"{directory}: unexpected archive set")
    return {name: sums[name] for name in sorted(expected)}


def attest(archive, digest, workflow, revision, *, bundle=None, release_tag=None):
    verification_args = ["--bundle", bundle] if bundle is not None else []
    if release_tag is not None:
        verification_args += ["--source-ref", f"refs/tags/{release_tag}", "--signer-digest", revision]
    proof = json.loads(subprocess.check_output([
        "gh", "attestation", "verify", archive, "--repo", REPOSITORY, "--deny-self-hosted-runners",
        "--signer-workflow", f"{REPOSITORY}/.github/workflows/{workflow}",
        "--source-digest", revision, "--format", "json", *verification_args,
    ], timeout=90))
    require(any(
        [subject["digest"].get("sha256") for subject in entry["verificationResult"]["statement"]["subject"]
         if subject["name"] == archive.name] == [digest]
        for entry in proof
    ), f"no matching attested filename and SHA-256: {archive.name}")


def archives(apple, ordinary, version, revision, go_version, targets=TARGETS, *,
             source_root=ROOT, bundle=None, release_workflows=None):
    if apple is not None and ordinary is not None:
        require(apple.resolve() != ordinary.resolve(), "use separate Apple and ordinary directories")
    release_tag = version if re.fullmatch(TAG, version) else None
    if release_tag is None:
        require(release_workflows is None, "release workflows cannot be used for a local recipe")
        apple_workflow, linux_workflow = "apple-distribution.yml", "snapshot.yml"
    else:
        require(release_workflows is not None and all(re.fullmatch(WORKFLOW, name) for name in release_workflows),
                "release requires --apple-workflow and --linux-workflow filenames")
        apple_workflow, linux_workflow = release_workflows
    selected = {}
    for os_name, directory, workflow in (
        ("darwin", apple, apple_workflow), ("linux", ordinary, linux_workflow),
    ):
        os_targets = [target for target in targets if target.startswith(os_name + "_")]
        if not os_targets:
            continue
        option = "--apple" if os_name == "darwin" else "--ordinary"
        require(directory is not None, f"provide {option} for a Cask with {os_name} archives")
        sums = manifest(directory, version, os_name, os_targets)
        for target in os_targets:
            name = archive_name(version, target)
            path = regular(directory / name)
            digest = sums[name]
            require(digest not in {value[1] for value in selected.values()}, f"duplicate archive: {name}")
            require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"invalid SHA-256: {name}")
            attest(path, digest, workflow, revision, bundle=bundle, release_tag=release_tag)
            with tempfile.TemporaryDirectory() as work, redirect_stdout(sys.stderr):
                # The shared inspector compares the archived documents with the source checkout.
                binary = extract(directory, name, digest, Path(work), source_root=source_root)
                verify_binary(binary, target, revision, False, go_version, source_root=source_root)
            selected[target] = path, digest
    return selected


def render(version, revision, recipe, selected):
    token, cask_version = channel(version, revision, recipe)
    require(recipe is not None or selected.keys() == set(TARGETS), "release requires all four archives")
    lines = [
        f"# Clisati {version} · Git {revision}",
        f'cask "{token}" do',
        f'  version "{cask_version}"',
        "",
    ]
    for os_name, block in (("darwin", "on_macos"), ("linux", "on_linux")):
        os_lines = []
        for arch, arch_block in (("arm64", "on_arm"), ("amd64", "on_intel")):
            archive = selected.get(f"{os_name}_{arch}")
            if archive is None:
                continue
            path, digest = archive
            if recipe is not None:
                root = path.resolve().parent.as_uri()
                url = f"{root}/clisati_#{{version.csv.first}}_{os_name}_{arch}.tar.gz"
            else:
                root = f"https://github.com/{REPOSITORY}/releases/download/v#{{version}}"
                url = f"{root}/clisati_v#{{version}}_{os_name}_{arch}.tar.gz"
            os_lines += [f"    {arch_block} do", f'      sha256 "{digest}"', f'      url "{url}"', "    end"]
        if os_lines:
            lines += [f"  {block} do", *os_lines, "  end", ""]
    lines += [
        '  name "Clisati"',
        '  desc "Local terminal training"',
        f'  homepage "https://github.com/{REPOSITORY}"',
        "",
        "  # Create without replacing; remove only a link to this staged archive.",
        "  postflight_steps do",
        '    symlink "clisati", "bin/clisati", target_base: :homebrew_prefix, remove_on_uninstall: true',
        "  end",
        "end",
    ]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="exact tag or clean snapshot label")
    parser.add_argument("revision", help="full Git SHA")
    parser.add_argument("--apple", type=Path, help="directory with the final signed macOS archives")
    parser.add_argument("--ordinary", type=Path, help="directory with the qualified Linux archives")
    parser.add_argument("--apple-workflow", help="reviewed release provenance workflow filename for macOS")
    parser.add_argument("--linux-workflow", help="reviewed release provenance workflow filename for Linux")
    parser.add_argument("--go", required=True, help="Go version used to build the archives, without the go prefix")
    parser.add_argument("--recipe", type=int, help="local-only Cask recipe revision, with file:// URLs")
    parser.add_argument("--recipe-target", choices=TARGETS, help="restrict a local recipe to one target archive")
    parser.add_argument("--source-root", type=Path, default=ROOT, help="checkout used to compare archived documents")
    parser.add_argument("--attestation-bundle", type=Path, help="local Sigstore bundle for a single recipe target")
    args = parser.parse_args()
    try:
        channel(args.version, args.revision, args.recipe)
        require(args.recipe_target is None or args.recipe is not None, "--recipe-target requires --recipe")
        require(args.attestation_bundle is None or args.recipe_target is not None,
                "--attestation-bundle requires --recipe-target")
        require((args.apple_workflow is None) == (args.linux_workflow is None),
                "provide both release workflow filenames together")
        release_workflows = (args.apple_workflow, args.linux_workflow) if args.apple_workflow is not None else None
        targets = (args.recipe_target,) if args.recipe_target is not None else TARGETS
        selected = archives(args.apple, args.ordinary, args.version, args.revision, args.go, targets,
                            source_root=args.source_root, bundle=args.attestation_bundle,
                            release_workflows=release_workflows)
        sys.stdout.write(render(args.version, args.revision, args.recipe, selected))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
