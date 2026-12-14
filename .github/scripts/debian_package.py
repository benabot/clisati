"""Build P5.4 Debian recipes from the pinned, attested Clisati snapshot."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import installation_reference as reference
from snapshot import FILES, ROOT, TARGETS, archive_name, checksums, extract, require, snapshot_version, verify_binary


SHA = "1f313182bcef60f8744b387d2271d1810e31e091"
RUN = 49301610073
ARTIFACT = 16759987785
ZIP_DIGEST = "b75978fbe44a272274cfaad1d0f70c1e9ce2b977b42754eb7a47ab8395e39f4e"
INVOCATION = f"https://github.com/{reference.REPOSITORY}/actions/runs/{RUN}/attempts/1"
VERSION = snapshot_version(SHA)
GO_VERSION = "1.27.5"
NFPM_VERSION = "2.49.2"
ARCHES = ("arm64", "amd64")
RECIPES = ("1.0.0~p54.rc.1", "1.0.0~p54.stable", "1.0.1~p54.rc.1", "1.0.1~p54.stable")
CONFIG = ROOT / "packaging" / "debian"
DOCUMENTS = ("copyright", *(name for name in FILES if name != "clisati"))


def linux_archive(arch):
    return archive_name(VERSION, f"linux_{arch}")


def package_name(version, arch):
    return f"clisati_{version}_{arch}.deb"


def unpack(work, output):
    expected = {"checksums.txt", *(archive_name(VERSION, target) for target in TARGETS)}
    reference.extract_zip(work / "snapshot.zip", ZIP_DIGEST, output, expected)
    sums = checksums(output, VERSION)
    for name, checksum in sorted(sums.items()):
        require(reference.digest(output / name) == checksum, f"invalid SHA-256: {name}")
        print(f"OK manifest: {checksum}  {name}", flush=True)
    return sums


def fetch(work, arches):
    run = reference.api(f"actions/runs/{RUN}")
    artifact = reference.api(f"actions/artifacts/{ARTIFACT}")
    reference.matches(run, {"id": RUN, "path": reference.WORKFLOW, "event": "push", "status": "completed",
                            "conclusion": "success", "head_sha": SHA, "head_branch": "dev", "run_attempt": 1},
                      "Snapshot run")
    reference.check_artifact_source(run, artifact, RUN, ARTIFACT, SHA)
    reference.matches(artifact, {"id": ARTIFACT, "name": "clisati-snapshot-1", "digest": f"sha256:{ZIP_DIGEST}"},
                      "Snapshot artifact")
    print(f"OK {INVOCATION}, artifact {ARTIFACT}, expires {artifact['expires_at']}", flush=True)
    reference.download_zip(work / "snapshot.zip", ARTIFACT)
    with tempfile.TemporaryDirectory(dir=work) as temp:
        sums = unpack(work, Path(temp) / "archives")
        for arch in arches:
            reference.download_bundle(work / f"{arch}.jsonl", sums[linux_archive(arch)])


def reference_documents(repo, source):
    git = ["git", "-C", repo]
    for name in DOCUMENTS[1:]:
        (source / name).write_bytes(subprocess.check_output([*git, "show", f"{SHA}:{name}"], timeout=30))
    return subprocess.check_output([*git, "show", "-s", "--format=%ct", SHA], text=True, timeout=30).strip()


def copyright_bytes(source):
    # Debian permits a plain-text copyright file. Preserve every legal notice verbatim.
    upstream = f"Clisati upstream sources: https://github.com/{reference.REPOSITORY}/tree/{SHA}\n\n"
    return upstream.encode() + (source / "LICENSE").read_bytes() + b"\n" + (source / "THIRD_PARTY_NOTICES.md").read_bytes()


def build_arch(work, archives, source, sums, epoch, arch, nfpm, output):
    archive = linux_archive(arch)
    reference.verify_attestation(archives / archive, sums[archive], work / f"{arch}.jsonl",
                                 reference.WORKFLOW, SHA, INVOCATION)
    stage = output / f"payload-{arch}"
    stage.mkdir()
    binary = extract(archives, archive, sums[archive], stage, source_root=source)
    verify_binary(binary, f"linux_{arch}", SHA, False, GO_VERSION, source_root=source)
    print(f"OK {arch} binary SHA-256: {reference.digest(binary)}", flush=True)
    for name in DOCUMENTS:
        data = copyright_bytes(source) if name == "copyright" else (source / name).read_bytes()
        (stage / name).write_bytes(data)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        recipe = Path(temp)
        for name in ("preinst", "nfpm.yaml"):
            shutil.copyfile(CONFIG / name, recipe / name)
        for name in FILES.keys() | {"copyright"}:
            shutil.copyfile(stage / name, recipe / name)
        env = {"SOURCE_DATE_EPOCH": epoch, "CLISATI_DEB_ARCH": arch}
        for version in RECIPES:
            path = output / package_name(version, arch)
            subprocess.run([nfpm, "package", "--packager", "deb", "--target", path],
                           env=env | {"CLISATI_DEB_VERSION": version}, cwd=recipe, check=True, timeout=60)
            print(f"{reference.digest(path)}  {path.name}", flush=True)


def build(work, repo, arches, nfpm):
    info = subprocess.check_output([nfpm, "--version"], text=True, timeout=30)
    require(re.search(rf"(?m)^GitVersion:\s+v?{re.escape(NFPM_VERSION)}$", info), "unexpected nFPM version")
    print(f"nFPM {NFPM_VERSION}, Snapshot ZIP SHA-256 {ZIP_DIGEST}", flush=True)
    require(not (work / "packages").exists(), "package output already exists")
    # Publish the directory only after every requested package has been built.
    with tempfile.TemporaryDirectory(dir=work) as temp:
        temp = Path(temp)
        source = temp / "source"
        source.mkdir()
        epoch = reference_documents(repo, source)
        archives = temp / "archives"
        sums = unpack(work, archives)
        output = temp / "packages"
        output.mkdir()
        for arch in arches:
            build_arch(work, archives, source, sums, epoch, arch, nfpm, output)
        output.rename(work / "packages")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "build"))
    parser.add_argument("work", type=Path, help="existing work directory")
    parser.add_argument("--arch", choices=ARCHES, help="default: both architectures")
    parser.add_argument("--source-root", type=Path, default=ROOT, help="Git checkout containing the pinned source object")
    parser.add_argument("--nfpm", default="nfpm")
    args = parser.parse_args()
    work = args.work.resolve(strict=True)
    arches = (args.arch,) if args.arch else ARCHES
    if args.phase == "fetch":
        fetch(work, arches)
    else:
        nfpm = shutil.which(args.nfpm)
        require(nfpm, "nFPM not found")
        build(work, args.source_root, arches, str(Path(nfpm).resolve()))


if __name__ == "__main__":
    main()
