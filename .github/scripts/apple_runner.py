"""Short-lived credentials on the protected GitHub-hosted macOS runner only."""

import base64
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys


def security(*args):
    # The noninteractive security CLI takes passwords in argv. Never log argv or output.
    result = subprocess.run(["/usr/bin/security", *args], capture_output=True, timeout=30)
    if result.returncode:
        raise RuntimeError("keychain operation failed")
    return result.stdout.decode()


def take(name):
    value = os.environ.pop("APPLE_" + name, "")
    if not value:
        raise ValueError("missing credential")
    return value


def decode(value, path):
    with path.open("xb") as file:
        file.write(base64.b64decode(value, validate=True))


def check_identities(output, application, installer, team):
    matches = re.findall(r'^\s*\d+\)\s+([A-F0-9]{40}) "([^"]+)"\s*$', output, re.M)
    if len(matches) != 2 or application == installer:
        raise ValueError("unexpected identity count")
    for sha, role in ((application, "Application"), (installer, "Installer")):
        name = dict(matches).get(sha, "")
        if not name.startswith(f"Developer ID {role}: ") or not name.endswith(f"({team})"):
            raise ValueError("unexpected identity or team")


def cleanup(work):
    # EXIT may invoke cleanup in a fresh interpreter inheriting step secrets.
    for name in list(os.environ):
        if name.startswith("APPLE_"):
            del os.environ[name]
    failures = []
    for name in ("application.bundle", "installer.bundle", "notary.p8"):
        try:
            (work / name).unlink(missing_ok=True)
        except Exception:
            failures.append(name)
    chain = work / "signing.keychain-db"
    saved = work / "search-list"
    try:
        if chain.exists():
            security("delete-keychain", chain)
            if chain.exists():
                failures.append("keychain")
    except Exception:
        failures.append("keychain")
    try:
        if saved.exists():
            security("list-keychains", "-d", "user", "-s", *shlex.split(saved.read_text()))
            saved.unlink()
    except Exception:
        failures.append("search list")
    if failures:
        raise RuntimeError("cleanup failed: " + ", ".join(failures))


def sign(work):
    identities = []
    for role, tool in (("APPLICATION", "codesign"), ("INSTALLER", "productsign")):
        identities.append((work / (role.lower() + ".bundle"), take(role + "_P12_BASE64"),
                           take(role + "_P12_PASSWORD"), "/usr/bin/" + tool))
    if identities[0][2] == identities[1][2]:
        raise ValueError("reused password")
    application = os.environ["APPLE_APPLICATION_CERT_SHA1"]
    installer = os.environ["APPLE_INSTALLER_CERT_SHA1"]
    team = os.environ["APPLE_TEAM_ID"]
    chain = work / "signing.keychain-db"
    password = os.urandom(32).hex()
    saved = security("list-keychains", "-d", "user")
    if not shlex.split(saved):
        raise ValueError("empty search list")
    (work / "search-list").write_text(saved)
    security("create-keychain", "-p", password, chain)
    security("set-keychain-settings", "-lut", "900", chain)
    security("unlock-keychain", "-p", password, chain)
    security("list-keychains", "-d", "user", "-s", chain)
    security("import", work / "g2.cer", "-k", chain, "-t", "cert")
    for path, data, passphrase, tool in identities:
        decode(data, path)
        security("import", path, "-k", chain, "-f", "pkcs12", "-x", "-P", passphrase, "-T", tool)
        path.unlink()
    security("set-key-partition-list", "-S", "apple-tool:,apple:", "-s", "-k", password, chain)
    check_identities(security("find-identity", "-v", "-p", "basic", chain), application, installer, team)
    subprocess.run(["scripts/apple-prepare.sh", application, installer, team, "--ci"], check=True)


def notarize(work):
    decode(take("NOTARY_API_KEY_BASE64"), work / "notary.p8")
    subprocess.run(["scripts/apple-notarize.sh", work, "--ci"], check=True)


def main(action):
    os.umask(0o077)
    temp = Path(os.environ["RUNNER_TEMP"]).resolve(strict=True)
    work = temp / "apple"
    ref = os.getenv("GITHUB_REF", "")
    release = ref.startswith("refs/tags/")
    workflow = "release.yml" if release else "apple-distribution.yml"
    if (sys.platform != "darwin" or os.getenv("RUNNER_ENVIRONMENT") != "github-hosted"
            or os.getenv("GITHUB_REPOSITORY") != "benabot/clisati"
            or (not release and (ref != "refs/heads/dev" or os.getenv("GITHUB_EVENT_NAME") != "push"))
            or os.getenv("GITHUB_RUN_ATTEMPT") != "1"
            or work.is_symlink() or Path.cwd() in work.parents):
        raise ValueError("invalid runner")
    if action == "cleanup":
        cleanup(work)
        return
    if (os.getenv("MODE") != "sign" or os.getenv("GITHUB_JOB") != "sign"
            or os.getenv("GITHUB_WORKFLOW_REF") != f"benabot/clisati/.github/workflows/{workflow}@{ref}"
            or not re.fullmatch("[a-f0-9]{40}", os.getenv("GITHUB_SHA", ""))
            or os.getenv("GITHUB_WORKFLOW_SHA") != os.environ["GITHUB_SHA"]):
        raise ValueError("invalid signing context")
    if not work.is_dir() or work.stat().st_mode & 0o077:
        raise ValueError("unsafe directory")
    try:
        if release:
            # -I excludes the script directory. Import the reviewed checkout next to this file.
            import json

            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from release_guard import github_context

            github_context(os.environ, json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()))
        {"sign": sign, "notarize": notarize}[action](work)
    finally:
        cleanup(work)


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except Exception:
        sys.exit("Apple credential, signing, notarization or cleanup step failed. No raw diagnostics emitted.")
