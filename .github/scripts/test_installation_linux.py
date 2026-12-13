"""Exercise the Go metadata checks without installing or running a binary."""

import json
from pathlib import Path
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


if __name__ == "__main__":
    unittest.main()
