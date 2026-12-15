"""Fetch and verify the exact Snapshot backing the installation qualification."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

from snapshot import ROOT, TARGETS, archive_name, checksums, extract, require, snapshot_version


REPOSITORY = "benabot/clisati"
REPOSITORY_ID = 1261857314
SOURCE_SHA = "1fa05f11b065970bac89fb9311f55b4ffec51055"
WORKFLOW = ".github/workflows/snapshot.yml"
RUN = 49138096843
ATTEMPT = 1
ARTIFACT = 16686895520
ZIP_DIGEST = "4a2e44409eb2c429c5287d136467605aac14df6619a854a6119ee2f599e1e2d6"
TARGET = "linux_amd64"
VERSION = snapshot_version(SOURCE_SHA)
ARCHIVE = archive_name(VERSION, TARGET)
INVOCATION = f"https://github.com/{REPOSITORY}/actions/runs/{RUN}/attempts/{ATTEMPT}"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{REPOSITORY}/{path}"], timeout=60))


def matches(record, expected, label):
    for key, value in expected.items():
        require(record.get(key) == value, f"{label}: unexpected {key}")


def check_run(run, artifact):
    matches(run, {"id": RUN, "path": WORKFLOW, "event": "push", "status": "completed", "conclusion": "success",
                  "head_sha": SOURCE_SHA, "head_branch": "dev", "run_attempt": ATTEMPT}, "Snapshot run")
    check_artifact_source(run, artifact, RUN, ARTIFACT, SOURCE_SHA)
    matches(artifact, {"id": ARTIFACT, "name": f"clisati-snapshot-{ATTEMPT}", "digest": f"sha256:{ZIP_DIGEST}"},
            "Snapshot artifact")


def check_artifact_source(run, artifact, run_id, artifact_id, source_sha, *, head_ref="dev"):
    for repo in ("repository", "head_repository"):
        matches(run[repo], {"id": REPOSITORY_ID, "full_name": REPOSITORY}, f"Workflow {repo}")
    require(artifact.get("expired") is False,
            f"Artifact {artifact_id} has expired or its expiration could not be verified")
    matches(artifact["workflow_run"], {"id": run_id, "repository_id": REPOSITORY_ID,
            "head_repository_id": REPOSITORY_ID, "head_branch": head_ref, "head_sha": source_sha}, "Artifact source")


def unpack(work):
    archive_path = work / "snapshot.zip"
    archives = work / "archives"
    expected = {"checksums.txt", *(archive_name(VERSION, target) for target in TARGETS)}
    extract_zip(archive_path, ZIP_DIGEST, archives, expected)
    sums = checksums(archives, VERSION)
    for name, checksum in sorted(sums.items()):
        require(digest(archives / name) == checksum, f"invalid SHA-256: {name}")
        print(f"OK manifest: {checksum}  {name}", flush=True)
    return sums[ARCHIVE]


def extract_zip(archive_path, zip_digest, archives, expected):
    require(digest(archive_path) == zip_digest, "Transfer ZIP SHA-256 differs")
    archives.mkdir()
    with zipfile.ZipFile(archive_path) as snapshot:
        require(sorted(snapshot.namelist()) == sorted(expected), "unexpected transfer ZIP contents")
        for name in sorted(expected):
            with snapshot.open(name) as source, (archives / name).open("xb") as destination:
                shutil.copyfileobj(source, destination)


def download_zip(path, artifact_id):
    with path.open("xb") as output:
        subprocess.run(["gh", "api", f"repos/{REPOSITORY}/actions/artifacts/{artifact_id}/zip"],
                       stdout=output, check=True, timeout=120)


def fetch(work):
    run = api(f"actions/runs/{RUN}")
    artifact = api(f"actions/artifacts/{ARTIFACT}")
    check_run(run, artifact)
    print(f"OK {REPOSITORY} {WORKFLOW} {INVOCATION}, artifact {ARTIFACT} expires {artifact['expires_at']}", flush=True)
    download_zip(work / "snapshot.zip", ARTIFACT)
    archive_digest = unpack(work)
    print(f"OK Snapshot ZIP sha256:{ZIP_DIGEST}", flush=True)
    download_bundle(work / "attestations.jsonl", archive_digest)


def download_bundle(path, archive_digest):
    documents = api(f"attestations/sha256:{archive_digest}")["attestations"]
    require(documents, f"no attestation bundle for sha256:{archive_digest}")
    with path.open("x") as output:
        output.writelines(json.dumps(item["bundle"]) + "\n" for item in documents)


def check_attestation(proof, archive_digest, *, invocation=INVOCATION, archive=ARCHIVE):
    for entry in proof:
        result = entry["verificationResult"]
        certificate = result["signature"]["certificate"]
        subjects = result["statement"]["subject"]
        if (certificate.get("runInvocationURI") == invocation
                and certificate.get("sourceRepositoryIdentifier") == str(REPOSITORY_ID)
                and certificate.get("buildTrigger") == "push"
                and [item["digest"].get("sha256") for item in subjects if item["name"] == archive] == [archive_digest]):
            return
    raise ValueError(f"no attestation with the exact signed invocation and subject {archive}")


def verify(work, source_root, go_version):
    archives = work / "archives"
    bundle = work / "attestations.jsonl"
    archive_digest = checksums(archives, VERSION)[ARCHIVE]
    require(digest(archives / ARCHIVE) == archive_digest, "Linux AMD64 archive SHA-256 differs")
    verify_attestation(archives / ARCHIVE, archive_digest, bundle, WORKFLOW, SOURCE_SHA, INVOCATION)
    with tempfile.TemporaryDirectory() as temp:
        binary = extract(archives, ARCHIVE, archive_digest, Path(temp), source_root=source_root)
        print(f"Reference binary SHA-256: {digest(binary)}", flush=True)
    render_recipes(work, archives, bundle, TARGET, SOURCE_SHA, source_root, go_version)


def verify_attestation(archive, archive_digest, bundle, workflow, source_sha, invocation, *, ref="refs/heads/dev"):
    proof = json.loads(subprocess.check_output([
        "gh", "attestation", "verify", archive, "--bundle", bundle, "--repo", REPOSITORY,
        "--deny-self-hosted-runners", "--signer-workflow", f"{REPOSITORY}/{workflow}", "--signer-digest", source_sha,
        "--source-digest", source_sha, "--source-ref", ref, "--format", "json",
    ], timeout=90))
    check_attestation(proof, archive_digest, invocation=invocation, archive=archive.name)
    print(f"OK attestation: {invocation}, {archive.name}, sha256:{archive_digest}", flush=True)


def render_recipes(work, archives, bundle, target, source_sha, source_root, go_version):
    option = "--apple" if target.startswith("darwin_") else "--ordinary"
    for recipe in (1, 2):
        with (work / f"clisati-test-{recipe}.rb").open("x") as output:
            subprocess.run([
                sys.executable, "-B", ROOT / "scripts" / "homebrew-cask.py", snapshot_version(source_sha),
                source_sha, option, archives, "--go", go_version, "--recipe", str(recipe), "--recipe-target", target,
                "--source-root", source_root, "--attestation-bundle", bundle,
            ], check=True, stdout=output, timeout=120)


def check_checkout(source_root, source_sha):
    head = subprocess.check_output(["git", "-C", source_root, "rev-parse", "HEAD"], text=True).strip()
    require(head == source_sha, "reference checkout SHA differs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "verify"))
    parser.add_argument("work", type=Path)
    parser.add_argument("source_sha")
    parser.add_argument("--source-root", type=Path)
    parser.add_argument("--go")
    args = parser.parse_args()
    require(args.source_sha == SOURCE_SHA, "unexpected reference SHA")
    if args.phase == "fetch":
        fetch(args.work)
    else:
        require(args.source_root and args.go, "verification requires a reference checkout and Go version")
        check_checkout(args.source_root, SOURCE_SHA)
        verify(args.work, args.source_root, args.go)


if __name__ == "__main__":
    main()
