import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import apple_ci
import release_ci as ci
import release_publish as publication
import release_guard as guard
from release_guard import category, debian_version, installer_version, validate
from snapshot import TARGETS, archive_name


class ReleaseGuardTest(unittest.TestCase):
    def setUp(self):
        repo = tempfile.TemporaryDirectory()
        self.addCleanup(repo.cleanup)
        self.repo = repo.name
        self.git("init", "--quiet")
        self.git("commit", "--allow-empty", "--no-gpg-sign", "-m", "stable base")
        self.stable = self.git("rev-parse", "HEAD")
        self.git("update-ref", "refs/remotes/origin/main", self.stable)
        self.git("tag", "v1.0.0")
        self.git("commit", "--allow-empty", "--no-gpg-sign", "-m", "candidate")
        self.candidate = self.git("rev-parse", "HEAD")
        self.git("tag", "--no-sign", "-a", "v1.0.0-rc.1", "-m", "candidate")
        self.git("tag", "v1.0.1")

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", self.repo, "-c", "user.name=Fixture",
             "-c", "user.email=fixture@example.invalid", *args], text=True,
        ).strip()

    def authorize(self, **overrides):
        args = {
            "repo": self.repo, "event": "push", "ref": "refs/tags/v1.0.0-rc.1",
            "expected": self.candidate, "built": self.candidate, "channel": "github",
            "authorization": f"v1.0.0-rc.1 {self.candidate} github",
        }
        return validate(**(args | overrides))

    def test_semver(self):
        self.assertEqual(category("0.0.0-snapshot.012abc-dirty"), "snapshot")
        self.assertEqual(category("v1.2.3-rc.1+build.007"), "prerelease")
        self.assertEqual(category("v1.2.3+build.007"), "stable")
        for version in ("vv1.0.0", "v1.0", "v01.0.0", "v1.0.0-rc.01", "v1.0.0-rc..1", "v1.0.0+"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                category(version)

    def test_authorized_annotated_candidate_and_lightweight_stable(self):
        self.assertNotEqual(self.git("rev-parse", "refs/tags/v1.0.0-rc.1"), self.candidate)
        self.assertEqual(self.authorize(), "prerelease")
        self.git("checkout", "--quiet", "--detach", self.stable)
        self.assertEqual(self.authorize(
            ref="refs/tags/v1.0.0", expected=self.stable, built=self.stable,
            authorization=f"v1.0.0 {self.stable} github",
        ), "stable")

    def test_refusals(self):
        cases = [
            ("required Git ref", {"ref": "refs/tags/v1.0.0-rc.2"}),
            ("invalid SemVer", {"ref": "refs/tags/v1.0"}),
            ("built commit differ", {"built": self.stable}),
            ("built commit differ", {"ref": "refs/tags/v1.0.0"}),
            ("missing or different", {"authorization": None}),
            ("missing or different", {"authorization": f"v1.0.0-rc.1 {self.stable} github"}),
            ("missing or different", {"authorization": f"v1.0.0-rc.2 {self.candidate} github"}),
            ("version tag event", {"ref": "refs/heads/dev"}),
            ("version tag event", {"event": "pull_request"}),
            ("stable Homebrew channel", {"channel": "homebrew-stable"}),
            ("missing or different", {"channel": "homebrew-rc"}),
            ("snapshots cannot be published", {"ref": "refs/tags/v0.0.0-snapshot.abc"}),
            ("tip of origin/main", {"ref": "refs/tags/v1.0.1",
                                    "authorization": f"v1.0.1 {self.candidate} github"}),
        ]
        for message, overrides in cases:
            with self.subTest(overrides=overrides), self.assertRaisesRegex(ValueError, message):
                self.authorize(**overrides)

    def test_homebrew_requires_authorization_for_the_exact_channel(self):
        self.assertEqual(self.authorize(
            channel="homebrew-rc", authorization=f"v1.0.0-rc.1 {self.candidate} homebrew-rc",
        ), "prerelease")
        self.git("checkout", "--quiet", "--detach", self.stable)
        args = {"ref": "refs/tags/v1.0.0", "expected": self.stable, "built": self.stable}
        self.assertEqual(self.authorize(
            **args, channel="homebrew-stable", authorization=f"v1.0.0 {self.stable} homebrew-stable",
        ), "stable")
        with self.assertRaisesRegex(ValueError, "candidate Homebrew channel"):
            self.authorize(**args, channel="homebrew-rc", authorization=f"v1.0.0 {self.stable} homebrew-rc")

    def test_checkout_mismatch(self):
        self.git("checkout", "--quiet", "--detach", self.stable)
        with self.assertRaisesRegex(ValueError, "checkout and built commit differ"):
            self.authorize()


TAG = "v1.0.0-rc.1"
REF = f"refs/tags/{TAG}"
SHA = "a" * 40
WORKFLOW_ENV = {
    "GITHUB_REPOSITORY": guard.REPOSITORY, "GITHUB_REPOSITORY_ID": guard.REPOSITORY_ID,
    "GITHUB_REF": REF, "GITHUB_REF_NAME": TAG, "GITHUB_REF_PROTECTED": "true", "RUNNER_ENVIRONMENT": "github-hosted",
    "GITHUB_SHA": SHA, "GITHUB_WORKFLOW_REF": f"{guard.REPOSITORY}/{guard.WORKFLOW}@{REF}", "GITHUB_WORKFLOW_SHA": SHA,
    "GITHUB_EVENT_NAME": "push",
}
EVENT = {"repository": {"full_name": guard.REPOSITORY, "id": int(guard.REPOSITORY_ID), "fork": False},
         "ref": REF, "created": True, "deleted": False, "forced": False, "after": SHA}


class TagContextTests(unittest.TestCase):
    def test_only_exact_protected_tag_context_runs(self):
        self.assertEqual(guard.github_context(WORKFLOW_ENV, EVENT), (TAG, SHA))
        self.assertEqual(guard.github_context(WORKFLOW_ENV | {"GITHUB_EVENT_NAME": "workflow_dispatch"},
                                    EVENT | {"ref": TAG}), (TAG, SHA))
        for key, wrong in {"GITHUB_REF": "refs/heads/dev", "GITHUB_REF_NAME": "dev",
                           "GITHUB_REF_PROTECTED": "false", "GITHUB_REPOSITORY_ID": "1",
                           "GITHUB_WORKFLOW_REF": "other", "GITHUB_WORKFLOW_SHA": "b" * 40,
                           "GITHUB_EVENT_NAME": "pull_request", "RUNNER_ENVIRONMENT": "self-hosted"}.items():
            with self.subTest(key=key), self.assertRaises(ValueError):
                guard.github_context(WORKFLOW_ENV | {key: wrong}, EVENT)
        for override in ({"forced": True}, {"created": False}, {"deleted": True}, {"after": ""}):
            with self.subTest(override=override), self.assertRaises(ValueError):
                guard.github_context(WORKFLOW_ENV, EVENT | override)

    def test_versions_follow_existing_release_policy(self):
        tags = ("v1.0.0-rc.1", "v1.0.0-rc.10", "v1.0.0-rc.998", "v1.0.0", "v1.0.1-rc.1")
        self.assertEqual([debian_version(tag) for tag in tags],
                         ["1.0.0~rc.1", "1.0.0~rc.10", "1.0.0~rc.998", "1.0.0", "1.0.1~rc.1"])
        self.assertEqual([installer_version(tag) for tag in tags], ["1.0.1", "1.0.10", "1.0.998", "1.0.999", "1.0.1001"])
        for bad in ("v1.0.0-rc.0", "v1.0.0-rc.999", "v01.0.0", "v1.0.0+build", "v1.0.0-beta.1"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                installer_version(bad)
        self.assertEqual(ci.deb_name(TAG, "arm64"), "clisati_1.0.0-rc.1_arm64.deb")


class ReleaseAssetsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def fixture(self, dirname, files, manifest=True, *, prefix=b"fixture"):
        directory = self.root / dirname
        directory.mkdir()
        for name in files:
            (directory / name).write_bytes(prefix + name.encode())
        if manifest:
            (directory / "checksums.txt").write_text(ci.checksum_text(
                {name: ci.digest(directory / name) for name in files}))
        return directory

    def assemble_fixture(self, tag):
        names = {archive_name(tag, target) for target in TARGETS}
        build = self.fixture("build", names, prefix=b"unsigned-")
        apple = self.fixture("apple-final", apple_ci.names(tag, True), prefix=b"signed-")
        (apple / "tickets.json").write_text("{}")
        debs = self.fixture("debs", {ci.deb_name(tag, arch) for arch in ci.ARCHES})
        fingerprint = apple_ci.fingerprint(apple_ci.manifest(apple, tag, True))
        output = self.root / "output"
        args = (self.root, tag, ci.digest(build / "checksums.txt"), fingerprint, ci.digest(debs / "checksums.txt"))
        with patch.dict(os.environ, GITHUB_OUTPUT=str(output), GITHUB_STEP_SUMMARY=str(output)):
            ci.assemble(*args)
        return build, apple, self.root / "release-assets", output

    def test_assembly_uses_only_final_macos_bytes_and_keeps_pkg_for_qualification(self):
        build, apple, final, output = self.assemble_fixture(TAG)
        sums = ci.check_manifest(final, ci.asset_names(TAG))
        mac = archive_name(TAG, "darwin_arm64")
        self.assertEqual(sums[mac], ci.digest(apple / mac))
        self.assertNotEqual(sums[mac], ci.digest(build / mac))
        pkg = apple_ci.names(TAG, True)[-1]
        self.assertNotIn(pkg, sums)
        self.assertIn(f"{ci.digest(apple / pkg)}  {pkg}", (self.root / "subjects.txt").read_text())
        self.assertEqual(ci.digest(self.root / "qualification-only" / pkg), ci.digest(apple / pkg))
        self.assertIn(f"manifest={ci.digest(final / 'checksums.txt')}", output.read_text())
        self.assertEqual(len(list(final.iterdir())), 7)

    def test_stable_pkg_is_the_eighth_public_file(self):
        tag = "v1.0.0"
        _, apple, final, _ = self.assemble_fixture(tag)
        sums = ci.check_manifest(final, ci.asset_names(tag))
        name = ci.pkg_name(tag)
        self.assertEqual(len(list(final.iterdir())), 8)
        self.assertEqual((final / name).read_bytes(), (apple / name).read_bytes())
        self.assertEqual(sums[name], ci.digest(apple / name))
        self.assertFalse((self.root / "qualification-only").exists())
        expected = sums | {"checksums.txt": ci.digest(final / "checksums.txt")}
        self.assertEqual((self.root / "subjects.txt").read_text(), ci.checksum_text(expected))
        self.assertIn(name, publication.notes(tag, SHA, "12", expected))
        subjects = [{"name": path, "digest": {"sha256": checksum}} for path, checksum in expected.items()]
        cert = {"sourceRepositoryIdentifier": guard.REPOSITORY_ID,
                "runInvocationURI": f"{guard.SOURCE}/actions/runs/12/attempts/2"}

        def verify(subjects):
            proof = {"signature": {"certificate": cert}, "statement": {"subject": subjects}}
            with patch.object(publication, "gh", return_value=json.dumps([{"verificationResult": proof}])):
                publication.verify_attestations(final, expected, tag, SHA, "12", "2")

        verify(subjects)
        with self.assertRaisesRegex(ValueError, "missing release attestation"):
            verify([item for item in subjects if item["name"] != name])
        (final / name).unlink()
        with self.assertRaisesRegex(ValueError, "asset set"):
            ci.check_manifest(final, ci.asset_names(tag))

    def test_source_exports_keep_exact_legal_documents_and_exclude_webp(self):
        for format_name, reader in (("tar", tarfile.open), ("zip", zipfile.ZipFile)):
            source = subprocess.check_output(
                ["git", "-C", ci.ROOT, "archive", f"--format={format_name}", "--prefix=clisati-fixture/", "HEAD"],
                timeout=30)
            bytestream = io.BytesIO(source)
            with (reader(fileobj=bytestream) if format_name == "tar" else reader(bytestream)) as archive:
                ci.verify_source_archive(archive)
        bytestream = io.BytesIO()
        with zipfile.ZipFile(bytestream, "w") as archive:
            archive.writestr("clisati-fixture/" + ci.EXCLUDED, b"excluded fixture")
        with zipfile.ZipFile(bytestream) as archive, self.assertRaisesRegex(ValueError, "excluded WebP"):
            ci.verify_source_archive(archive)

    def test_manifest_rejects_missing_extra_replaced_and_rehashed_assets(self):
        directory = self.fixture("final", {"first", "second"})
        manifest = ci.digest(directory / "checksums.txt")
        self.assertEqual(len(ci.check_manifest(directory, {"first", "second"}, manifest)), 2)
        with self.assertRaisesRegex(ValueError, "asset set"):
            ci.check_manifest(directory, {"first"}, manifest)
        (directory / "first").write_text("replaced")
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            ci.check_manifest(directory, {"first", "second"}, manifest)
        sums = {name: ci.digest(directory / name) for name in ("first", "second")}
        (directory / "checksums.txt").write_text(ci.checksum_text(sums))
        with self.assertRaisesRegex(ValueError, "differs from qualified job"):
            ci.check_manifest(directory, {"first", "second"}, manifest)

    def test_attestation_requires_trusted_run_identity_and_exact_subject(self):
        directory = self.fixture("final", {"first"})
        name = "first"
        checksum = ci.digest(directory / name)
        cert = {"sourceRepositoryIdentifier": guard.REPOSITORY_ID,
                "runInvocationURI": f"{guard.SOURCE}/actions/runs/12/attempts/2"}
        statement = {"subject": [{"name": name, "digest": {"sha256": checksum}}]}

        def verify(certificate, subject):
            result = {"signature": {"certificate": certificate}, "statement": subject}
            with patch.object(publication, "gh", return_value=json.dumps([{"verificationResult": result}])) as gh:
                publication.verify_attestations(directory, {name: checksum}, TAG, SHA, "12", "2")
                self.assertIn(REF, gh.call_args.args)
                self.assertIn(f"{guard.REPOSITORY}/{guard.WORKFLOW}", gh.call_args.args)
                self.assertEqual(gh.call_args.args.count(SHA), 2)

        verify(cert, statement)
        for invalid in (cert | {"sourceRepositoryIdentifier": "2"},
                        cert | {"runInvocationURI": f"{guard.SOURCE}/actions/runs/123/attempts/2"},
                        cert | {"runInvocationURI": f"{guard.SOURCE}/actions/runs/12/attempts/1"}):
            with self.assertRaisesRegex(ValueError, "missing release attestation"):
                verify(invalid, statement)
        with self.assertRaisesRegex(ValueError, "missing release attestation"):
            verify(cert, {"subject": statement["subject"] * 2})

    def test_draft_resumes_exact_assets_and_refuses_partial_publication(self):
        for case in ("new", "resume", "lost-upload", "wrong-digest", "public", "stable", "revoked"):
            with self.subTest(case=case):
                directory = self.fixture(case, {"first"})
                names = {"first", "checksums.txt"}
                expected = {name: ci.digest(directory / name) for name in names}
                tag = "v1.0.0" if case == "stable" else TAG
                prerelease = tag == TAG
                release = {"id": 21, "tag_name": tag, "name": f"Clisati {tag}", "draft": case != "public",
                           "prerelease": prerelease, "body": publication.notes(tag, SHA, "12", expected)}
                assets = {}
                changes = []
                checks = []

                def add(name):
                    assets[name] = {"name": name, "state": "uploaded", "digest": f"sha256:{expected[name]}",
                                    "size": (directory / name).stat().st_size}

                if case != "new":
                    add("checksums.txt")
                if case == "wrong-digest":
                    assets["checksums.txt"]["digest"] = "sha256:" + "0" * 64

                def pages(endpoint):
                    if "/assets?" in endpoint:
                        return list(assets.values())
                    return [] if case == "new" else [release]

                def api(endpoint, *args):
                    if endpoint == "releases":
                        self.assertEqual(case, "new")
                        self.assertIn("draft=true", args)
                        self.assertIn("prerelease=true", args)
                        self.assertIn("make_latest=false", args)
                        changes.append("draft")
                        return release
                    self.assertEqual(endpoint, "releases/21")
                    if args:
                        self.assertIn(f"make_latest={str(not prerelease).lower()}", args)
                        self.assertEqual(set(assets), names)
                        changes.append("published")
                        return release | {"draft": False, "published_at": "fixture", "html_url": "fixture"}
                    return release

                def upload(*args):
                    self.assertEqual(args[:3], ("release", "upload", tag))
                    self.assertIn(args[3].name, names - assets.keys())
                    if case != "lost-upload":
                        add(args[3].name)

                def recheck():
                    checks.append("checked")
                    if case == "revoked" and len(checks) == 2:
                        raise ValueError("authorization revoked")

                with patch.object(publication, "pages", side_effect=pages), patch.object(publication, "api", side_effect=api), \
                        patch.object(publication, "gh", side_effect=upload):
                    if case in ("new", "resume", "stable"):
                        publication.publish(directory, expected, tag, SHA, "12", prerelease, recheck)
                        self.assertEqual(changes, ["draft", "published"] if case == "new" else ["published"])
                    else:
                        with self.assertRaises(ValueError):
                            publication.publish(directory, expected, tag, SHA, "12", prerelease, recheck)
                        self.assertEqual(changes, [])

    def test_workflow_requires_native_qualification_and_separates_privileges(self):
        workflow = (guard.ROOT / guard.WORKFLOW).read_text()
        jobs, publish = workflow.split("\n  publish:\n")
        stages, attest = jobs.split("\n  attest:\n")
        self.assertIn("needs: [build, linux, debian, debian-native, sign, macos]", stages)
        self.assertIn("needs: [build, assemble, attest]", publish)
        self.assertNotIn("always()", publish)
        self.assertIn("environment: github-release", publish)
        self.assertIn("environment: apple-signing", stages)
        self.assertIn("id-token: write", attest)
        self.assertIn("steps.subjects.outputs.attempt", attest)
        self.assertIn("needs.attest.outputs.attempt", publish)
        self.assertNotIn("checkout", attest)
        self.assertNotIn("contents: write", jobs)
        self.assertNotIn("APPLE_", publish)
        self.assertNotIn("CLISATI_RELEASE_AUTHORIZATION", jobs)


if __name__ == "__main__":
    unittest.main()
