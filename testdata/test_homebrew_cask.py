"""Focused tests for Cask generation; no network or private files."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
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
            [("apple-distribution.yml", SHA)] * 2 + [("snapshot.yml", SHA)] * 2,
        )
        ruby = cask.render(VERSION, SHA, 1, result)
        for path, digest in result.values():
            url = path.resolve().as_uri().replace(VERSION, "#{version.csv.first}")
            self.assertIn(f'sha256 "{digest}"\n      url "{url}"', ruby)
        self.assertEqual(ruby, cask.render(VERSION, SHA, 1, result))

    def test_linux_recipe_selects_one_attested_archive_without_apple(self):
        target = "linux_arm64"
        with (
            patch.object(cask, "attest") as attest,
            patch.object(cask, "extract") as extract,
            patch.object(cask, "verify_binary") as verify_binary,
        ):
            result = cask.archives(None, self.ordinary, VERSION, SHA, "1.27.5", (target,))
        path, digest = self.selected[target]
        self.assertEqual(result, {target: (path, digest)})
        attest.assert_called_once_with(path, digest, "snapshot.yml", SHA, bundle=None, release_tag=None)
        extract.assert_called_once()
        self.assertEqual(extract.call_args.args[:3], (self.ordinary, path.name, digest))
        verify_binary.assert_called_once_with(extract.return_value, target, SHA, False, "1.27.5", source_root=cask.ROOT)
        ruby = cask.render(VERSION, SHA, 1, result)
        self.assertIn('cask "clisati-test"', ruby)
        self.assertIn("on_linux do\n    on_arm do", ruby)
        self.assertIn(digest, ruby)
        self.assertNotIn("on_macos", ruby)
        self.assertNotIn("on_intel", ruby)
        for tag in ("v1.0.0-rc.1", "v1.0.0"):
            with self.subTest(tag=tag), self.assertRaisesRegex(ValueError, "release requires all four archives"):
                cask.render(tag, SHA, None, result)

    def test_amd64_recipe_uses_reference_documents_and_local_bundle(self):
        target = "linux_amd64"
        bundle = self.ordinary / "attestations.jsonl"
        source_root = self.ordinary.parent / "reference"
        with (
            patch.object(cask.subprocess, "check_output") as run,
            patch.object(cask, "extract") as extract,
            patch.object(cask, "verify_binary") as verify_binary,
        ):
            path, digest = self.selected[target]
            run.return_value = json.dumps([{"verificationResult": {"statement": {
                "subject": [{"name": path.name, "digest": {"sha256": digest}}],
            }}}])
            result = cask.archives(None, self.ordinary, VERSION, SHA, "1.27.5", (target,),
                                   source_root=source_root, bundle=bundle)
            self.assertEqual(result, {target: (path, digest)})
            self.assertEqual(run.call_args.args[0][-2:], ["--bundle", bundle])
            self.assertEqual(extract.call_args.kwargs, {"source_root": source_root})
            self.assertEqual(verify_binary.call_args.kwargs, {"source_root": source_root})
            ruby = cask.render(VERSION, SHA, 2, result)
            self.assertIn("on_linux do\n    on_intel do", ruby)
            self.assertNotIn("on_arm", ruby)

    def test_recipe_target_requires_a_recipe_revision(self):
        for target in cask.TARGETS:
            with self.subTest(target=target):
                result = subprocess.run([
                    sys.executable, "-B", spec.origin, "v1.0.0-rc.1", SHA, "--go", "1.27.5",
                    "--recipe-target", target,
                ], check=False, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("--recipe-target requires --recipe", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_darwin_recipe_with_only_its_archive_and_a_local_bundle(self):
        source_root = self.apple.parent / "historical"
        for target, arch in (("darwin_arm64", "arm"), ("darwin_amd64", "intel")):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as work:
                directory = Path(work)
                original, digest = self.selected[target]
                path = directory / original.name
                path.write_bytes(original.read_bytes())
                bundle = directory / "attestations.jsonl"
                (directory / "checksums.txt").write_text(f"{digest}  {path.name}\n")
                with (
                    patch.object(cask, "attest") as attest,
                    patch.object(cask, "extract") as extract,
                    patch.object(cask, "verify_binary") as verify_binary,
                ):
                    result = cask.archives(directory, None, VERSION, SHA, "1.27.5", (target,),
                                           source_root=source_root, bundle=bundle)
                self.assertEqual(result, {target: (path, digest)})
                attest.assert_called_once_with(path, digest, "apple-distribution.yml", SHA,
                                               bundle=bundle, release_tag=None)
                self.assertEqual(extract.call_args.args[:3], (directory, path.name, digest))
                self.assertEqual(extract.call_args.kwargs, {"source_root": source_root})
                verify_binary.assert_called_once_with(extract.return_value, target, SHA, False, "1.27.5",
                                                      source_root=source_root)
                ruby = cask.render(VERSION, SHA, 2, result)
                self.assertIn('cask "clisati-test"', ruby)
                self.assertIn(f"on_macos do\n    on_{arch} do", ruby)
                self.assertNotIn("on_linux", ruby)

    def test_required_directory_depends_on_selected_targets(self):
        for apple, ordinary, targets, option in (
            (None, self.ordinary, ("darwin_amd64",), "--apple"),
            (self.apple, None, ("linux_amd64",), "--ordinary"),
            (None, self.ordinary, cask.TARGETS, "--apple"),
            (self.apple, None, cask.TARGETS, "--ordinary"),
        ):
            with self.subTest(targets=targets, option=option), patch.object(cask, "attest"), \
                    patch.object(cask, "extract"), patch.object(cask, "verify_binary"):
                with self.assertRaisesRegex(ValueError, f"provide {option}"):
                    cask.archives(apple, ordinary, VERSION, SHA, "1.27.5", targets)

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
        target = "linux_arm64"
        path, _ = self.selected[target]
        path.write_text("changed")
        with self.assertRaisesRegex(ValueError, "invalid SHA-256"):
            self.verify()
        with patch.object(cask, "attest") as attest:
            with self.assertRaisesRegex(ValueError, "invalid SHA-256"):
                cask.archives(None, self.ordinary, VERSION, SHA, "1.27.5", (target,))
            attest.assert_not_called()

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
                cask.attest(path, digest, "apple-distribution.yml", SHA)
            subjects[0]["name"] = path.name
            run.return_value = json.dumps(proof)
            cask.attest(path, digest, "apple-distribution.yml", SHA)
            subjects.append({"name": path.name, "digest": {"sha256": "0" * 64}})
            run.return_value = json.dumps(proof)
            with self.assertRaisesRegex(ValueError, "no matching attested filename"):
                cask.attest(path, digest, "apple-distribution.yml", SHA)

    def test_public_attestation_requires_the_source_tag_and_signer_commit(self):
        path, digest = self.selected["darwin_arm64"]
        tag = "v1.0.0-rc.1"
        with patch.object(cask.subprocess, "check_output") as run:
            run.side_effect = subprocess.CalledProcessError(1, ["gh"], stderr=b"source ref mismatch")
            with self.assertRaises(subprocess.CalledProcessError):
                cask.attest(path, digest, "fixture-apple.yml", SHA, release_tag=tag)
            command = run.call_args.args[0]
            for flag, value in {
                "--repo": cask.REPOSITORY,
                "--signer-workflow": f"{cask.REPOSITORY}/.github/workflows/fixture-apple.yml",
                "--source-digest": SHA,
                "--source-ref": f"refs/tags/{tag}",
                "--signer-digest": SHA,
            }.items():
                self.assertEqual(command[command.index(flag) + 1], value)
            self.assertIn("--deny-self-hosted-runners", command)
            self.assertNotIn("--bundle", command)

    def test_public_casks_render_the_four_versioned_release_urls(self):
        for tag, token in (("v1.0.0", "clisati"), ("v1.0.0-rc.1", "clisati-rc")):
            with self.subTest(tag=tag):
                # Synthetic archives and attestation results, never publication inputs.
                for directory in (self.apple, self.ordinary):
                    lines = []
                    for target, (original, digest) in self.selected.items():
                        if original.parent == directory:
                            name = cask.archive_name(tag, target)
                            (directory / name).write_bytes(target.encode())
                            lines.append(f"{digest}  {name}\n")
                    for archive in directory.glob("*.tar.gz"):
                        if not archive.name.startswith(f"clisati_{tag}_"):
                            archive.unlink()
                    (directory / "checksums.txt").write_text("".join(lines))
                workflows = ("fixture-apple.yml", "fixture-linux.yaml")
                with patch.object(cask, "attest") as attest, patch.object(cask, "extract"), \
                        patch.object(cask, "verify_binary"):
                    selected = cask.archives(self.apple, self.ordinary, tag, SHA, "1.27.5",
                                             release_workflows=workflows)
                self.assertEqual(
                    [(call.args[2], call.kwargs["release_tag"]) for call in attest.call_args_list],
                    [(workflows[0], tag)] * 2 + [(workflows[1], tag)] * 2,
                )
                ruby = cask.render(tag, SHA, None, selected)
                self.assertEqual([line for line in ruby.splitlines() if line.startswith("cask ")],
                                 [f'cask "{token}" do'])
                self.assertIn(f'version "{tag[1:]}"', ruby)
                rendered_urls = {
                    line.strip().removeprefix('url "').removesuffix('"').replace("#{version}", tag[1:])
                    for line in ruby.splitlines() if line.strip().startswith('url "')
                }
                self.assertEqual(rendered_urls, {
                    f"https://github.com/{cask.REPOSITORY}/releases/download/{tag}/{cask.archive_name(tag, target)}"
                    for target in cask.TARGETS
                })
                self.assertEqual(ruby.count('sha256 "'), 4)

    def test_workflow_options_cannot_mix_recipe_and_public_provenance(self):
        for version, workflows in (
            ("v1.0.0", None),
            ("v1.0.0", ("../fixture-apple.yml", "fixture-linux.yml")),
            (VERSION, ("fixture-apple.yml", "fixture-linux.yml")),
        ):
            with self.subTest(version=version, workflows=workflows), self.assertRaisesRegex(ValueError, "workflow"):
                cask.archives(self.apple, self.ordinary, version, SHA, "1.27.5", release_workflows=workflows)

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
