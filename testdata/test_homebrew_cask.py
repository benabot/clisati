"""Focused tests for Cask generation; no network or private files."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "homebrew_cask", Path(__file__).resolve().parents[1] / "scripts" / "homebrew-cask.py"
)
cask = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cask)

SHA = "a" * 40
VERSION = f"0.0.0-snapshot.{SHA}"


class CaskTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.apple = Path(work.name) / "apple"
        self.ordinary = Path(work.name) / "ordinary"
        self.selected = {}
        for directory, prefix in ((self.apple, "darwin"), (self.ordinary, "linux")):
            directory.mkdir()
            lines = []
            for target in cask.TARGETS:
                if target.startswith(prefix):
                    name = cask.archive_name(VERSION, target)
                    path = directory / name
                    content = target.encode()
                    path.write_bytes(content)
                    digest = hashlib.sha256(content).hexdigest()
                    self.selected[target] = path, digest
                    lines.append(f"{digest}  {name}\n")
            (directory / "checksums.txt").write_text("".join(lines))

    def verify(self):
        with patch.object(cask, "attest") as attest, patch.object(cask, "extract"), patch.object(cask, "verify_binary"):
            result = cask.archives(self.apple, self.ordinary, VERSION, SHA, "1.27.5")
        return result, attest

    def test_selects_all_four_with_independent_workflows(self):
        result, attest = self.verify()
        self.assertEqual(result, self.selected)
        self.assertEqual(
            [call.args[2:] for call in attest.call_args_list],
            [("apple-distribution", SHA)] * 2 + [("snapshot", SHA)] * 2,
        )
        ruby = cask.render(VERSION, SHA, 1, result)
        for path, digest in result.values():
            url = path.resolve().as_uri().replace(VERSION, "#{version.csv.first}")
            self.assertIn(f'sha256 "{digest}"\n      url "{url}"', ruby)
        self.assertEqual(ruby, cask.render(VERSION, SHA, 1, result))

    def test_missing_and_unexpected_archive(self):
        path, _ = self.selected["darwin_arm64"]
        path.rename(self.apple / "wrong-version.tar.gz")
        with self.assertRaisesRegex(ValueError, "unexpected archive set"):
            self.verify()

    def test_duplicate_manifest_entry(self):
        manifest = self.apple / "checksums.txt"
        manifest.write_text(manifest.read_text() * 2)
        with self.assertRaisesRegex(ValueError, "duplicate checksum"):
            self.verify()

    def test_altered_archive(self):
        path, _ = self.selected["linux_arm64"]
        path.write_text("changed")
        with self.assertRaisesRegex(ValueError, "invalid SHA-256"):
            self.verify()

    def test_repeated_digest(self):
        one, old_digest = self.selected["darwin_amd64"]
        other, digest = self.selected["darwin_arm64"]
        one.write_bytes(other.read_bytes())
        manifest = self.apple / "checksums.txt"
        manifest.write_text(manifest.read_text().replace(old_digest, digest))
        with self.assertRaisesRegex(ValueError, "duplicate archive"):
            self.verify()

    def test_attestation_must_name_this_exact_archive(self):
        path, digest = self.selected["darwin_arm64"]
        subjects = [{"name": "different-name", "digest": {"sha256": digest}}]
        with patch.object(cask.subprocess, "check_output") as run:
            proof = [{"verificationResult": {"statement": {"subject": subjects}}}]
            run.return_value = json.dumps(proof)
            with self.assertRaisesRegex(ValueError, "no matching attested filename"):
                cask.attest(path, digest, "apple-distribution", SHA)
            subjects[0]["name"] = path.name
            run.return_value = json.dumps(proof)
            cask.attest(path, digest, "apple-distribution", SHA)
            subjects.append({"name": path.name, "digest": {"sha256": "0" * 64}})
            run.return_value = json.dumps(proof)
            with self.assertRaisesRegex(ValueError, "no matching attested filename"):
                cask.attest(path, digest, "apple-distribution", SHA)

    def test_channels_distinguish_snapshot_candidate_and_stable(self):
        self.assertEqual(cask.channel(VERSION, SHA, 2), ("clisati-test", f"{VERSION},2"))
        self.assertEqual(cask.channel("v1.0.0-rc.1", SHA, None), ("clisati-rc", "1.0.0-rc.1"))
        self.assertEqual(cask.channel("v1.0.0", SHA, None), ("clisati", "1.0.0"))
        for version, revision, recipe in (
            (VERSION, SHA, None), ("v1.0.0-rc.1", SHA, 2), (VERSION, "b" * 40, 1), (VERSION, SHA, 0)
        ):
            with self.assertRaises(ValueError):
                cask.channel(version, revision, recipe)


if __name__ == "__main__":
    unittest.main()
