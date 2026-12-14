"""Targeted P5.4 archive and workflow authorization regression tests."""

import hashlib
import io
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import textwrap
import unittest
import warnings
import zipfile

import debian_package as deb
import installation_reference as reference
from snapshot import FILES, ROOT, extract


class ArchiveTests(unittest.TestCase):
    def test_build_rejects_an_unpinned_zip_before_extraction(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "snapshot.zip").write_bytes(b"not the pinned ZIP")
            with self.assertRaisesRegex(ValueError, "ZIP SHA-256 differs"):
                deb.unpack(root, root / "archives")
            self.assertFalse((root / "archives").exists())

    def test_zip_rejects_duplicate_and_unexpected_paths(self):
        for extra in ("checksums.txt", "../unexpected"):
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                archive = root / "snapshot.zip"
                with warnings.catch_warnings(), zipfile.ZipFile(archive, "w") as out:
                    warnings.simplefilter("ignore", UserWarning)
                    out.writestr("checksums.txt", "")
                    out.writestr(extra, "")
                with self.assertRaisesRegex(ValueError, "unexpected transfer ZIP contents"):
                    reference.extract_zip(archive, reference.digest(archive), root / "archives", {"checksums.txt"})
                self.assertEqual(list((root / "archives").iterdir()), [])

    def test_tar_requires_digest_regular_members_and_exact_documents(self):
        for fault, message in (("checksum", "invalid SHA-256"), ("symlink", "invalid type"),
                               ("document", "document differs from checkout")):
            with self.subTest(fault=fault), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                name = deb.linux_archive("amd64")
                output = root / "output"
                output.mkdir()
                with tarfile.open(root / name, "w:gz") as archive:
                    for filename, mode in sorted(FILES.items()):
                        original = b"fixture"
                        (root / filename).write_bytes(original)
                        content = b"modified" if fault == "document" and filename == "LICENSE" else original
                        member = tarfile.TarInfo(filename)
                        member.mode = mode
                        member.uname = member.gname = "root"
                        member.size = len(content)
                        if fault == "symlink" and filename == "clisati":
                            member.type = tarfile.SYMTYPE
                            member.linkname = "elsewhere"
                            member.size = 0
                        archive.addfile(member, io.BytesIO(content))
                checksum = hashlib.sha256((root / name).read_bytes()).hexdigest() if fault != "checksum" else "0" * 64
                with self.assertRaisesRegex(ValueError, message):
                    extract(root, name, checksum, output, source_root=root)
                self.assertFalse((output / "clisati").exists())

    def test_attestation_requires_the_exact_signed_run_and_subject(self):
        archive, checksum = deb.linux_archive("amd64"), "a" * 64
        cert = {"sourceRepositoryIdentifier": str(reference.REPOSITORY_ID), "buildTrigger": "push",
                "runInvocationURI": deb.INVOCATION}
        statement = {"subject": [{"name": archive, "digest": {"sha256": checksum}}]}
        proof = [{"verificationResult": {"signature": {"certificate": cert}, "statement": statement}}]
        reference.check_attestation(proof, checksum, invocation=deb.INVOCATION, archive=archive)
        for invocation, subject in ((deb.INVOCATION + "0", archive), (deb.INVOCATION, deb.linux_archive("arm64"))):
            with self.subTest(invocation=invocation, subject=subject), self.assertRaisesRegex(ValueError, "signed invocation"):
                reference.check_attestation(proof, checksum, invocation=invocation, archive=subject)


class CampaignTests(unittest.TestCase):
    def test_gate_requires_exact_first_native_push(self):
        workflow = (ROOT / ".github" / "workflows" / "installation-qualification.yml").read_text()
        gate = re.search(r"(?ms)^        id: authorize-deb\n.*?^        run: \|\n((?: {10}[^\n]*\n)+)", workflow)
        self.assertIsNotNone(gate)
        script = textwrap.dedent(gate[1])
        for patch in ({}, {"APPROVED_SHA": ""}, {"APPROVED_SHA": "b" * 40}, {"PUSH_SHA": "b" * 40},
                      {"GITHUB_SHA": "a", "APPROVED_SHA": "a", "PUSH_SHA": "a"}, {"GITHUB_RUN_ATTEMPT": "2"},
                      {"GITHUB_REPOSITORY": "somewhere/clisati"}, {"GITHUB_REPOSITORY_ID": "1"},
                      {"GITHUB_EVENT_NAME": "workflow_dispatch"}, {"GITHUB_REF": "refs/heads/dev"},
                      {"GITHUB_REF": "refs/heads/build/p53-installation"},
                      {"CAMPAIGN": "pkg"}, {"PUSH_DELETED": "true"}, {"PUSH_FORCED": "true"}, {"REPOSITORY_FORK": "true"},
                      {"RUNNER_ENVIRONMENT": "self-hosted"}, {"RUNNER_OS": "macOS"}, {"RUNNER_ARCH": "ARM64"},
                      {"TEST_MACHINE": "aarch64"}, {"TEST_UID": "0"}):
            with self.subTest(patch=patch), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                for name, value in (("uname", "TEST_MACHINE"), ("id", "TEST_UID")):
                    tool = root / name
                    tool.write_text(f'#!/bin/sh\nprintf "%s\\n" "${value}"\n')
                    tool.chmod(0o755)
                env_file = root / "runtime-env"
                env = {"PATH": f"{root}:/usr/bin:/bin", "RUNNER_TEMP": str(root), "GITHUB_ENV": str(env_file),
                       "P54_SOURCE_SHA": deb.SHA, "GITHUB_REPOSITORY": "benabot/clisati", "GITHUB_REPOSITORY_ID": "1261857314",
                       "GITHUB_EVENT_NAME": "push", "GITHUB_REF": "refs/heads/build/p54-debian", "CAMPAIGN": "deb",
                       "GITHUB_RUN_ATTEMPT": "1", "GITHUB_SHA": "a" * 40, "APPROVED_SHA": "a" * 40, "PUSH_SHA": "a" * 40,
                       "PUSH_DELETED": "false", "PUSH_FORCED": "false", "REPOSITORY_FORK": "false",
                       "RUNNER_ENVIRONMENT": "github-hosted", "RUNNER_OS": "Linux", "RUNNER_ARCH": "X64",
                       "TEST_MACHINE": "x86_64", "TEST_UID": "1000"} | patch
                outcome = subprocess.run(["/bin/bash", "-euo", "pipefail", "-c", script],
                                         capture_output=True, text=True, env=env, timeout=30)
                if patch:
                    self.assertEqual(outcome.returncode, 1, outcome.stderr)
                    self.assertIn("Qualification refused", outcome.stderr)
                    self.assertFalse(env_file.exists())
                else:
                    self.assertEqual(outcome.returncode, 0, outcome.stderr)
                    self.assertEqual(env_file.read_text(), f"P54_WORK={root}/clisati-p54-deb\n")


if __name__ == "__main__":
    unittest.main()
