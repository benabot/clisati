"""Publish only the complete, qualified draft for the authorized tag."""

import json
import os
import re
from pathlib import Path
import subprocess

from release_ci import asset_names, check_manifest, digest
from release_guard import REPOSITORY, REPOSITORY_ID, SOURCE, WORKFLOW, github_checkout, validate
from snapshot import ROOT, require


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True, timeout=180)


def api(endpoint, *args):
    return json.loads(gh("api", f"repos/{REPOSITORY}/{endpoint}", *args))


def pages(endpoint):
    return [entry for page in api(endpoint, "--paginate", "--slurp") for entry in page]


def verify_attestations(directory, expected, tag, sha, run_id, attempt):
    invocation = f"{SOURCE}/actions/runs/{run_id}/attempts/{attempt}"
    for name, checksum in sorted(expected.items()):
        proof = json.loads(gh("attestation", "verify", directory / name, "--repo", REPOSITORY,
                              "--deny-self-hosted-runners", "--signer-workflow", f"{REPOSITORY}/{WORKFLOW}",
                              "--source-ref", f"refs/tags/{tag}", "--source-digest", sha,
                              "--signer-digest", sha, "--format", "json"))
        verified = [item["verificationResult"] for item in proof]
        require(any(
            result["signature"]["certificate"].get("sourceRepositoryIdentifier") == REPOSITORY_ID
            and re.fullmatch(re.escape(invocation),
                             result["signature"]["certificate"].get("runInvocationURI", ""))
            and [subject["digest"].get("sha256") for subject in result["statement"]["subject"]
                 if subject["name"] == name] == [checksum]
            and ("-rc." in tag or sorted((subject["name"], subject["digest"].get("sha256", ""))
                                          for subject in result["statement"]["subject"]) == sorted(expected.items()))
            for result in verified
        ), f"missing release attestation from this run: {name}")


def check_assets(assets, expected, directory, *, complete):
    found = set()
    for asset in assets:
        name = asset["name"]
        require(name in expected and name not in found and asset["state"] == "uploaded"
                and asset["digest"] == "sha256:" + expected[name]
                and asset["size"] == (directory / name).stat().st_size, f"unexpected remote asset: {name}")
        found.add(name)
    require(not complete or found == expected.keys(), "draft asset inventory is incomplete")
    return sorted(expected.keys() - found)


def notes(tag, sha, run_id, sums):
    stable = "-rc." not in tag
    label = "Stable release" if stable else "Release candidate"
    installer = ("The signed and notarized macOS Installer is included. " if stable
                 else "The macOS Installer package is reserved for qualification. ")
    return (
        f"{label} **{tag}** · commit [{sha}]({SOURCE}/commit/{sha}).\n\n"
        "Clisati provides local terminal training with a built-in English and French corpus.\n\n"
        "### Downloads\n\n"
        + "".join(f"- `{name}`\n" for name in sorted(sums))
        + "\nThe macOS archives contain signed and notarized executables. "
        + installer
        + "The Debian packages are direct downloads.\n\n"
        f"Verify SHA-256 with `checksums.txt`. [Build and qualification]({SOURCE}/actions/runs/{run_id}).\n"
        f"<!-- clisati:{tag}:{sha}:{run_id}:{sums['checksums.txt']} -->\n"
    )


def publish(directory, expected, tag, sha, run_id, prerelease, recheck):
    body = notes(tag, sha, run_id, expected)
    releases = [item for item in pages("releases?per_page=100") if item["tag_name"] == tag]
    require(len(releases) <= 1, "more than one release for the tag")
    recheck()
    if releases:
        release = releases[0]
    else:
        release = api("releases", "-X", "POST", "-f", f"tag_name={tag}", "-f", f"target_commitish={sha}",
                      "-f", f"name=Clisati {tag}", "-f", f"body={body}", "-F", "draft=true",
                      "-F", f"prerelease={str(prerelease).lower()}", "-f", "make_latest=false")

    endpoint = f"releases/{int(release['id'])}"

    def draft():
        item = api(endpoint)
        require(item["tag_name"] == tag and item["draft"] is True and item["prerelease"] is prerelease
                and item["name"] == f"Clisati {tag}" and item["body"] == body,
                "existing release is public or differs from this authorized draft")

    draft()
    for name in check_assets(pages(f"{endpoint}/assets?per_page=100"), expected, directory, complete=False):
        require(digest(directory / name) == expected[name], f"local asset changed: {name}")
        gh("release", "upload", tag, directory / name, "--repo", REPOSITORY)
    recheck()
    draft()
    check_assets(pages(f"{endpoint}/assets?per_page=100"), expected, directory, complete=True)
    published = api(endpoint, "-X", "PATCH", "-F", "draft=false",
                    "-f", f"make_latest={str(not prerelease).lower()}")
    require(published["tag_name"] == tag and published["draft"] is False
            and published["prerelease"] is prerelease and published["published_at"], "publication response differs")
    check_assets(pages(f"{endpoint}/assets?per_page=100"), expected, directory, complete=True)
    print(f"Published {tag} with {len(expected)} assets: {published['html_url']}")


def main():
    directory = Path(os.environ["RUNNER_TEMP"]) / "qualified" / "release-assets"
    built = os.environ["BUILT_SHA"]

    def recheck():
        tag, sha = github_checkout()
        kind = validate(ROOT, os.environ["GITHUB_EVENT_NAME"], os.environ["GITHUB_REF"], sha, built,
                        "github", os.environ.get("CLISATI_RELEASE_AUTHORIZATION"))
        return tag, sha, kind

    tag, sha, kind = recheck()
    sums = check_manifest(directory, asset_names(tag), os.environ["RELEASE_MANIFEST"])
    expected = sums | {"checksums.txt": os.environ["RELEASE_MANIFEST"]}
    run_id = os.environ["GITHUB_RUN_ID"]
    verify_attestations(directory, expected, tag, sha, run_id, os.getenv("ATTESTATION_ATTEMPT"))
    publish(directory, expected, tag, sha, run_id, kind == "prerelease", recheck)


if __name__ == "__main__":
    main()
