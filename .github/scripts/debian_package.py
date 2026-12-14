"""Package verified Linux binaries for P5.4 recipes or tagged releases."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import installation_reference as reference
from release_ci import ARCHES, GO_VERSION, checksum_text, deb_name, digest, package_name
from release_guard import debian_version
from snapshot import FILES, ROOT, TARGETS, archive_name, checksums, extract, require, snapshot_version, verify_binary


SHA = "1f313182bcef60f8744b387d2271d1810e31e091"
RUN = 49301610073
ARTIFACT = 16759987785
ZIP_DIGEST = "b75978fbe44a272274cfaad1d0f70c1e9ce2b977b42754eb7a47ab8395e39f4e"
INVOCATION = f"https://github.com/{reference.REPOSITORY}/actions/runs/{RUN}/attempts/1"
VERSION = snapshot_version(SHA)
NFPM_VERSION = "2.49.2"
RECIPES = ("1.0.0~p54.rc.1", "1.0.0~p54.stable", "1.0.1~p54.rc.1", "1.0.1~p54.stable")
CONFIG = ROOT / "packaging" / "debian"
DOCUMENTS = ("copyright", *(name for name in FILES if name != "clisati"))


def linux_archive(arch):
    return archive_name(VERSION, f"linux_{arch}")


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


def reference_documents(repo, source, sha=SHA):
    git = ["git", "-C", repo]
    for name in DOCUMENTS[1:]:
        (source / name).write_bytes(subprocess.check_output([*git, "show", f"{sha}:{name}"], timeout=30))
    return subprocess.check_output([*git, "show", "-s", "--format=%ct", sha], text=True, timeout=30).strip()


def copyright_bytes(source, sha=SHA):
    # Debian permits a plain-text copyright file. Preserve every legal notice verbatim.
    upstream = f"Clisati upstream sources: https://github.com/{reference.REPOSITORY}/tree/{sha}\n\n"
    return upstream.encode() + (source / "LICENSE").read_bytes() + b"\n" + (source / "THIRD_PARTY_NOTICES.md").read_bytes()


def build_arch(work, archives, source, sums, epoch, arch, nfpm, output):
    archive = linux_archive(arch)
    reference.verify_attestation(archives / archive, sums[archive], work / f"{arch}.jsonl",
                                 reference.WORKFLOW, SHA, INVOCATION)
    package_arch(archives, source, sums, epoch, arch, nfpm, output,
                 sha=SHA, version=VERSION, versions=RECIPES)


def package_arch(archives, source, sums, epoch, arch, nfpm, output, *, sha, version, versions):
    archive = archive_name(version, f"linux_{arch}")
    stage = output / f"payload-{arch}"
    stage.mkdir()
    binary = extract(archives, archive, sums[archive], stage, source_root=source)
    verify_binary(binary, f"linux_{arch}", sha, False, GO_VERSION, source_root=source)
    print(f"OK {arch} binary SHA-256: {reference.digest(binary)}", flush=True)
    for name in DOCUMENTS:
        data = copyright_bytes(source, sha) if name == "copyright" else (source / name).read_bytes()
        (stage / name).write_bytes(data)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        recipe = Path(temp)
        for name in ("preinst", "nfpm.yaml"):
            shutil.copyfile(CONFIG / name, recipe / name)
        for name in FILES.keys() | {"copyright"}:
            shutil.copyfile(stage / name, recipe / name)
        env = {"SOURCE_DATE_EPOCH": epoch, "CLISATI_DEB_ARCH": arch}
        for deb_version in versions:
            path = output / package_name(deb_version, arch)
            subprocess.run([nfpm, "package", "--packager", "deb", "--target", path],
                           env=env | {"CLISATI_DEB_VERSION": deb_version}, cwd=recipe, check=True, timeout=60)
            print(f"{reference.digest(path)}  {path.name}", flush=True)


def verify_nfpm(nfpm):
    info = subprocess.check_output([nfpm, "--version"], text=True, timeout=30)
    require(re.search(rf"(?m)^GitVersion:\s+v?{re.escape(NFPM_VERSION)}$", info), "unexpected nFPM version")


def build(work, repo, arches, nfpm):
    verify_nfpm(nfpm)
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


def build_release(work, repo, nfpm, *, archives, tag, sha, manifest):
    verify_nfpm(nfpm)
    version = debian_version(tag)
    require(digest(archives / "checksums.txt") == manifest, "qualified GoReleaser manifest differs")
    sums = checksums(archives, tag)
    require(not (work / "packages").exists(), "package output already exists")
    with tempfile.TemporaryDirectory(dir=work) as directory:
        temp = Path(directory)
        source = temp / "source"
        stage = temp / "stage"
        output = temp / "packages"
        for path in (source, stage, output):
            path.mkdir()
        epoch = reference_documents(repo, source, sha)
        for arch in ARCHES:
            package_arch(archives, source, sums, epoch, arch, nfpm, stage,
                         sha=sha, version=tag, versions=(version,))
        packages = {deb_name(tag, arch) for arch in ARCHES}
        for arch in ARCHES:
            (stage / package_name(version, arch)).rename(output / deb_name(tag, arch))
        (output / "checksums.txt").write_text(checksum_text({name: digest(output / name) for name in packages}))
        output.rename(work / "packages")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "build", "release"))
    parser.add_argument("work", type=Path, help="existing work directory")
    parser.add_argument("--arch", choices=ARCHES, help="default: both architectures")
    parser.add_argument("--source-root", type=Path, default=ROOT, help="Git checkout containing the pinned source object")
    parser.add_argument("--nfpm", default="nfpm")
    parser.add_argument("--archives", type=Path)
    parser.add_argument("--tag")
    parser.add_argument("--sha")
    parser.add_argument("--manifest")
    args = parser.parse_args()
    work = args.work.resolve(strict=True)
    arches = (args.arch,) if args.arch else ARCHES
    if args.phase == "fetch":
        fetch(work, arches)
    else:
        nfpm = shutil.which(args.nfpm)
        require(nfpm, "nFPM not found")
        nfpm = str(Path(nfpm).resolve())
        if args.phase == "release":
            require(args.arch is None and all((args.archives, args.tag, args.sha, args.manifest)),
                    "tagged packaging requires both architectures and the qualified build identity")
            build_release(work, args.source_root, nfpm, archives=args.archives, tag=args.tag,
                          sha=args.sha, manifest=args.manifest)
        else:
            build(work, args.source_root, arches, nfpm)


if __name__ == "__main__":
    main()
