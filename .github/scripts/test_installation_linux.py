"""Exercise the installation assertions with synthetic command results."""

import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import installation_linux as linux


class GoMetadataTests(unittest.TestCase):
    def setUp(self):
        self.module = {"Path": linux.MODULE, "Version": linux.PSEUDO_VERSION, "Sum": "h1:" + "A" * 43 + "="}
        self.settings = [
            {"Key": "CGO_CPPFLAGS"},
            {"Key": "GOOS", "Value": "linux"},
            {"Key": "GOARCH", "Value": "amd64"},
        ]

    def qualify(self, *, extra_settings=(), module=None):
        metadata = {
            "Path": linux.PACKAGE, "GoVersion": "go1.27.5",
            "Main": self.module if module is None else module, "Settings": self.settings + list(extra_settings),
        }
        resolution = {"Path": linux.MODULE, "Version": linux.PSEUDO_VERSION, "Origin": {"Hash": linux.SOURCE_SHA}}
        outputs = [
            "go version go1.27.5 linux/amd64", json.dumps(resolution), "",
            "Class: ELF64\nData: little endian\nMachine: X86-64", "", json.dumps(metadata),
        ]
        with tempfile.TemporaryDirectory() as work, patch.object(linux, "command", side_effect=outputs), \
                patch.object(linux, "digest", return_value="a" * 64):
            _, sha = linux.qualify_go(Path(work), "1.27.5")
        return sha

    def test_accepts_omitted_empty_value_and_absent_revision(self):
        self.assertEqual(self.qualify(), "unknown")
        self.assertEqual(self.qualify(extra_settings=[{"Key": "vcs.revision", "Value": linux.SOURCE_SHA}]),
                         linux.SOURCE_SHA)

    def test_rejects_missing_or_wrong_target(self):
        for index, value in ((1, None), (1, "darwin"), (2, None), (2, "arm64")):
            with self.subTest(key=self.settings[index]["Key"], value=value):
                original = self.settings[index]
                self.settings[index] = {"Key": original["Key"]}
                if value is not None:
                    self.settings[index]["Value"] = value
                try:
                    with self.assertRaisesRegex(ValueError, "unexpected Go build target"):
                        self.qualify()
                finally:
                    self.settings[index] = original

    def test_rejects_wrong_module_version_checksum_or_replacement(self):
        for change in ({"Version": "v1.0.0"}, {"Sum": "invalid"}, {"Replace": {"Path": "local"}}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "unexpected Go binary module metadata"):
                self.qualify(module=self.module | change)

    def test_rejects_empty_or_wrong_revision_when_present(self):
        for setting in ({"Key": "vcs.revision"}, {"Key": "vcs.revision", "Value": "b" * 40}):
            with self.subTest(setting=setting), self.assertRaisesRegex(ValueError, "another Git revision"):
                self.qualify(extra_settings=[setting])


class HomebrewChecksumTests(unittest.TestCase):
    ACTUAL = "84b45dcacde271ef0ccecb27ebcf794067ef561ed2c8ecfc787e4639ee0b81c6"
    EXPECTED = "04b45dcacde271ef0ccecb27ebcf794067ef561ed2c8ecfc787e4639ee0b81c6"

    def check_refusal(self, stderr, *, stdout="", returncode=1):
        argv = ["brew", "fetch", "--cask", "--verbose", linux.CASK]
        result = subprocess.CompletedProcess(argv, returncode, stdout, stderr)
        with patch.object(linux.subprocess, "run", return_value=result), patch("builtins.print"):
            diagnostic = linux.command(argv, {}, reject=linux.CHECKSUM_REFUSAL)
        linux.check_checksum_diagnostic(diagnostic, self.EXPECTED, self.ACTUAL)

    def test_download_queue_diagnostic_from_runner(self):
        self.check_refusal(
            f"Error: Cask clisati-test ({linux.VERSION},1) reports different checksum: {self.EXPECTED}\n",
            stdout=f"       SHA-256 checksum of downloaded file: {' ' * 60}{self.ACTUAL}\n",
        )

    def test_checksum_exception_with_digest_labels_and_short_form(self):
        self.check_refusal(f"Error: SHA-256 mismatch\nExpected: {self.EXPECTED}\n  Actual: {self.ACTUAL}\n")
        self.check_refusal("Error: checksum mismatch\n")

    def test_rejects_mismatched_or_malformed_reported_digests(self):
        for expected, actual in ((self.ACTUAL, self.ACTUAL), (self.EXPECTED, self.EXPECTED), ("invalid", self.ACTUAL)):
            with self.subTest(expected=expected, actual=actual), self.assertRaisesRegex(ValueError, "wrong .* SHA-256"):
                self.check_refusal(f"Error: SHA-256 mismatch\nExpected: {expected}\nActual: {actual}\n")
        with self.assertRaisesRegex(ValueError, "wrong expected SHA-256"):
            self.check_refusal(f"Error: Cask clisati-test ({linux.VERSION},1) reports different checksum: {self.ACTUAL}\n")
        with self.assertRaisesRegex(ValueError, "wrong downloaded SHA-256"):
            self.check_refusal(
                f"Error: Cask clisati-test ({linux.VERSION},1) reports different checksum: {self.EXPECTED}\n",
                stdout=f"SHA-256 checksum of downloaded file: {self.EXPECTED}\n",
            )

    def test_rejects_unrelated_errors_and_successful_exit(self):
        for message in (
            "Error: Download failed: connection refused",
            "Error: Cask clisati-test has no SHA-256 checksum",
            f"Error: Cask other-cask (1) reports different checksum: {self.EXPECTED}",
            "Error: File exists @ syserr_fail2_in - bin/clisati",
        ):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, "expected refusal"):
                self.check_refusal(message)
        with self.assertRaisesRegex(ValueError, "expected refusal"):
            self.check_refusal("Error: SHA-256 mismatch", returncode=0)


if __name__ == "__main__":
    unittest.main()
