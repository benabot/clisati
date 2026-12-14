"""Validate tagged release identity and authorization without publishing."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]


REPOSITORY = "benabot/clisati"
REPOSITORY_ID = "1261857314"
WORKFLOW = ".github/workflows/release.yml"
SOURCE = f"https://github.com/{REPOSITORY}"

SEMVER = re.compile(
    r"v?(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
SHA = re.compile(r"[a-f0-9]{40}")
RC_TAG = re.compile(r"v[0-9]+\.[0-9]+\.[0-9]+-rc\.[1-9][0-9]*")
RELEASE_TAG = re.compile(
    r"v(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,5})\.(0|[1-9][0-9]{0,5})"
    r"(?:-rc\.([1-9][0-9]{0,2}))?"
)


def release_version(tag):
    match = RELEASE_TAG.fullmatch(tag)
    if not match or match[4] == "999":
        raise ValueError("expected a stable or RC tag compatible with the Installer version policy")
    return tag


def debian_version(tag):
    return release_version(tag)[1:].replace("-rc.", "~rc.")


def installer_version(tag):
    major, minor, patch, candidate = RELEASE_TAG.fullmatch(release_version(tag)).groups()
    return f"{major}.{minor}.{int(patch) * 1000 + int(candidate or '999')}"


def category(version):
    match = SEMVER.fullmatch(version)
    if not match:
        raise ValueError("invalid SemVer")
    prerelease = (match[4] or "").split(".")
    if any(part.isdigit() and len(part) > 1 and part.startswith("0") for part in prerelease):
        raise ValueError("invalid numeric prerelease identifier")
    if prerelease[0] == "snapshot":
        return "snapshot"
    return "prerelease" if match[4] else "stable"


def resolve(repo, ref):
    result = subprocess.run(
        ["git", "-C", repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}"],
        check=False, capture_output=True, text=True,
    )
    if result.returncode or not SHA.fullmatch(result.stdout.strip()):
        raise ValueError("required Git ref does not resolve to a commit")
    return result.stdout.strip()


def github_context(env, event):
    from snapshot import require

    ref = env["GITHUB_REF"]
    sha = env["GITHUB_SHA"]
    require(ref.startswith("refs/tags/"), "release requires a tag ref")
    tag = release_version(ref.removeprefix("refs/tags/"))
    repository = event["repository"]
    require(env["GITHUB_REPOSITORY"] == repository["full_name"] == REPOSITORY
            and str(repository["id"]) == env["GITHUB_REPOSITORY_ID"] == REPOSITORY_ID
            and repository["fork"] is False
            and env["GITHUB_REF_PROTECTED"] == "true"
            and env["RUNNER_ENVIRONMENT"] == "github-hosted"
            and SHA.fullmatch(sha)
            and env["GITHUB_WORKFLOW_REF"] == f"{REPOSITORY}/{WORKFLOW}@{ref}"
            and env["GITHUB_WORKFLOW_SHA"] == sha, "unexpected repository, runner or workflow")
    name = env["GITHUB_EVENT_NAME"]
    require(name in ("push", "workflow_dispatch"), "unexpected release event")
    require(env["GITHUB_REF_NAME"] == tag, "event tag name differs from the ref")
    if name == "push":
        require(event["ref"] == ref and event["created"] is True and event["deleted"] is False
                and event["forced"] is False and SHA.fullmatch(event["after"]), "unauthorized tag push")
    else:
        require(event["ref"] in (ref, tag), "dispatch ref differs from the tag")
    return tag, sha


def git_output(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args], text=True, timeout=90).strip()


def github_checkout():
    from snapshot import require

    env = os.environ
    event = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text())
    tag, sha = github_context(env, event)
    ref = env["GITHUB_REF"]
    fetched = "refs/clisati-release/tag"
    refspecs = [f"+{ref}:{fetched}"]
    if category(tag) == "stable":
        refspecs.append("+refs/heads/main:refs/remotes/origin/main")
    require(not git_output("status", "--porcelain", "--untracked-files=all"), "dirty release checkout")
    git_output("fetch", "--no-tags", SOURCE + ".git", *refspecs)
    require(resolve(ROOT, "HEAD") == resolve(ROOT, ref) == resolve(ROOT, fetched) == sha
            and git_output("rev-parse", ref) == git_output("rev-parse", fetched), "tag, remote and checkout differ")
    if env["GITHUB_EVENT_NAME"] == "push":
        require(event["after"] in (sha, git_output("rev-parse", fetched)), "push object differs from the tag")
    if category(tag) == "stable":
        require(resolve(ROOT, "refs/remotes/origin/main") == sha, "stable tag must match the fetched tip of main")
    return tag, sha


def validate(repo, event, ref, expected, built, channel, authorization):
    if event not in {"push", "workflow_dispatch"} or not ref.startswith("refs/tags/v"):
        raise ValueError("publication requires a version tag event")
    tag = ref.removeprefix("refs/tags/")
    kind = category(tag)
    if kind == "snapshot":
        raise ValueError("snapshots cannot be published")
    if channel == "homebrew-stable" and kind != "stable":
        raise ValueError("the stable Homebrew channel requires a stable release")
    if channel == "homebrew-rc" and not RC_TAG.fullmatch(tag):
        raise ValueError("the candidate Homebrew channel requires a release candidate")
    if not SHA.fullmatch(expected) or not SHA.fullmatch(built):
        raise ValueError("expected and built revisions must be full commit SHAs")
    if expected != built or expected != resolve(repo, ref) or expected != resolve(repo, "HEAD"):
        raise ValueError("tag, checkout and built commit differ")
    if authorization != f"{tag} {expected} {channel}":
        raise ValueError("missing or different release authorization")
    if kind == "stable" and expected != resolve(repo, "refs/remotes/origin/main"):
        raise ValueError("stable release must match the fetched tip of origin/main")
    return kind


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--installer-version":
        try:
            print(installer_version(sys.argv[2]))
        except ValueError as error:
            sys.exit(str(error))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--event", required=True)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--expected-sha", required=True)
    parser.add_argument("--built-sha", required=True)
    parser.add_argument("--channel", choices=("github", "homebrew-stable", "homebrew-rc"), required=True)
    args = parser.parse_args()
    try:
        kind = validate(
            args.repo, args.event, args.ref, args.expected_sha, args.built_sha,
            args.channel, os.environ.get("CLISATI_RELEASE_AUTHORIZATION"),
        )
    except ValueError as error:
        sys.exit(f"Release refused: {error}")
    print(f"Release authorization verified ({kind})")


if __name__ == "__main__":
    main()
