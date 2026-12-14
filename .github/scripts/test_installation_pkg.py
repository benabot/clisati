"""Non-privileged tests of the Installer job and its evidence requirements."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

import installation_pkg as pkg
import installation_pkg_reference as inputs


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        sha = "b" * 40
        self.env = {"GITHUB_REPOSITORY": pkg.REPOSITORY, "GITHUB_REPOSITORY_ID": str(pkg.REPOSITORY_ID),
                        "GITHUB_ACTIONS": "true", "GITHUB_EVENT_NAME": "push", "GITHUB_JOB": "pkg", "CAMPAIGN": "pkg",
                        "GITHUB_REF": pkg.REF, "GITHUB_RUN_ATTEMPT": "1", "GITHUB_SHA": sha, "APPROVED_SHA": sha,
                        "GITHUB_WORKFLOW_SHA": sha, "RUNNER_ENVIRONMENT": "github-hosted", "RUNNER_OS": "macOS",
                        "GITHUB_WORKFLOW_REF": f"{pkg.REPOSITORY}/.github/workflows/installation-qualification.yml@{pkg.REF}"}
        self.event = {"repository": {"full_name": pkg.REPOSITORY, "id": pkg.REPOSITORY_ID, "fork": False},
                          "after": sha, "ref": pkg.REF, "forced": False, "deleted": False}

    def test_only_exact_authorized_job(self):
        for target, arch in pkg.ARCH.items():
            env = self.env | {"P53_TARGET": target, "RUNNER_ARCH": arch}
            pkg.authorize(env, self.event, target)
            for key, wrong in {"GITHUB_REF": "refs/heads/dev", "GITHUB_REPOSITORY": "fork/clisati",
                                   "GITHUB_REPOSITORY_ID": "1", "GITHUB_RUN_ATTEMPT": "2", "GITHUB_JOB": "macos",
                                   "GITHUB_EVENT_NAME": "workflow_dispatch", "APPROVED_SHA": "a"*40, "CAMPAIGN": "linux",
                                   "GITHUB_WORKFLOW_SHA": "c"*40, "GITHUB_WORKFLOW_REF": "other", "GITHUB_ACTIONS": "",
                                   "RUNNER_ENVIRONMENT": "self-hosted", "RUNNER_OS": "Linux", "RUNNER_ARCH": "other"}.items():
                with self.subTest(key=key), self.assertRaises(ValueError):
                    pkg.authorize(env | {key: wrong}, self.event, target)
            for key in env:
                with self.subTest(missing=key), self.assertRaises(ValueError):
                    pkg.authorize({k: v for k, v in env.items() if k != key}, self.event, target)
            for change in ({"forced": True}, {"deleted": True}, {"after": "c"*40}, {"ref": "refs/heads/dev"},
                           {"repository": self.event["repository"] | {"fork": True}}):
                with self.assertRaises(ValueError):
                    pkg.authorize(env, self.event | change, target)

    def test_local_execution_never_reaches_privileged_tool(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(subprocess, "run") as tool:
            with self.assertRaises(ValueError):
                pkg.runner()
            with self.assertRaises(ValueError):
                pkg.Campaign.root(Mock(), "synthetic")
            tool.assert_not_called()

    @staticmethod
    def jobs():
        workflow = pkg.ROOT / ".github/workflows/installation-qualification.yml"
        return json.loads(subprocess.check_output(
            ["ruby", "-ryaml", "-rjson", "-e", 'puts JSON.generate(YAML.safe_load(STDIN.read).fetch("jobs"))'],
            input=workflow.read_text(), text=True))

    def test_pre_checkout_script(self):
        job = self.jobs()["pkg"]
        script = job["steps"][0]["run"].replace("/usr/sbin/sysctl", "fixture_sysctl")
        stubs = """
fixture_sysctl() { echo "$TRANSLATED"; }
uname() { echo "$MACHINE"; }
sw_vers() { echo "$VERSION"; }
id() { echo "$TEST_UID"; }
"""
        for row in job["strategy"]["matrix"]["include"]:
            env = self.env | job["env"] | {
                "PATH": "/usr/bin:/bin", "CAMPAIGN": "pkg", "APPROVED_SHA": self.env["GITHUB_SHA"],
                "PUSH_SHA": self.event["after"], "RUNNER_ARCH": row["arch"], "EXPECTED_ARCH": row["arch"],
                "MACHINE": row["machine"], "EXPECTED_MACHINE": row["machine"], "VERSION": "15.8.3",
                "TRANSLATED": "0", "TEST_UID": "501",
            }
            for change in ({}, {"TRANSLATED": "1"}, {"MACHINE": "other"}, {"VERSION": "13.0"},
                           {"RUNNER_ENVIRONMENT": "self-hosted"}, {"GITHUB_RUN_ATTEMPT": "2"}, {"CAMPAIGN": "macos"},
                           {"APPROVED_SHA": ""}, {"PUSH_SHA": "c" * 40}, {"TEST_UID": "0"}):
                with self.subTest(row=row, change=change), tempfile.TemporaryDirectory() as work:
                    log = Path(work) / "environment"
                    result = subprocess.run(["/bin/bash", "-eo", "pipefail", "-c", stubs + script],
                                            env=env | {"RUNNER_TEMP": work, "GITHUB_ENV": str(log)} | change,
                                            capture_output=True, check=False)
                    self.assertEqual(result.returncode, 1 if change else 0, result.stderr)
                    self.assertEqual(log.exists(), not change)

    def test_workflow_boundaries(self):
        jobs = self.jobs()
        for name, job in jobs.items():
            self.assertIn(f"vars.P53_QUALIFICATION_CAMPAIGN == '{name}'", job["if"])
        job = jobs["pkg"]
        for condition in ("github.run_attempt == '1'", "vars.P53_QUALIFICATION_SHA == github.sha",
                          "github.event_name == 'push'", pkg.REF, str(pkg.REPOSITORY_ID)):
            self.assertIn(condition, job["if"])
        self.assertIs(job["strategy"]["fail-fast"], False)
        self.assertEqual([(i["runner"], i["target"], i["arch"]) for i in job["strategy"]["matrix"]["include"]],
                         [("macos-15", "darwin_arm64", "ARM64"), ("macos-15-intel", "darwin_amd64", "X64")])
        self.assertEqual(job["env"]["P53_SNAPSHOT_SHA"], inputs.SHA)
        self.assertEqual(job["env"]["P53_APPLE_SHA"], pkg.apple.APPLE_SHA)
        self.assertNotRegex(json.dumps(job), r"secrets\.|upload-artifact|apple_runner|apple-notarize|: write")
        for step in job["steps"]:
            if "uses" in step:
                self.assertRegex(step["uses"], r"^actions/(checkout|setup-go)@[0-9a-f]{40}$")
                if "checkout" in step["uses"]:
                    self.assertIs(step["with"]["persist-credentials"], False)
            if "github.token" in json.dumps(step):
                self.assertIn("installation_pkg.py fetch", step["run"])
        self.assertIn("github-hosted", job["steps"][0]["run"])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.product = inputs.Product(Path("test.pkg"), "1.0.1", inputs.SHA, "abc", ("./bin", "./bin/clisati"), ())
        self.receipt = {"pkgid": pkg.IDENTIFIER, "pkg-version": "1.0.1", "install-location": "usr/local",
                        "volume": "/", "install-time": 123}

    def test_receipt_identity_and_bom(self):
        validate = pkg.validate_receipt
        validate(self.receipt, self.product, self.product.bom, inputs.FILES)
        for key in self.receipt:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(self.receipt | {key: 0}, self.product, self.product.bom, inputs.FILES)
        for rows in ((), self.product.bom * 2, self.product.bom + ("./other",)):
            with self.assertRaises(ValueError):
                validate(self.receipt, self.product, rows, inputs.FILES)
        for files in (inputs.FILES[1:], inputs.FILES + ("bin/other",), inputs.FILES * 2):
            with self.assertRaises(ValueError):
                validate(self.receipt, self.product, self.product.bom, files)

    def test_only_known_empty_appledouble_entries_are_optional(self):
        row = "./bin/._clisati\t100755\t0\t0\t0\t0"
        product = inputs.Product(Path("test.pkg"), "1.0.1", inputs.SHA, "abc", self.product.bom + (row,), ())
        pkg.validate_receipt(self.receipt, product, self.product.bom, inputs.FILES)
        pkg.validate_receipt(self.receipt, product, product.bom, inputs.FILES + ("bin/._clisati",))
        with self.assertRaises(ValueError):
            pkg.validate_receipt(self.receipt, product, self.product.bom + (row + "1",), inputs.FILES)

    def test_diagnostic_requires_exact_reason_and_failure(self):
        expected = "Cannot replace unowned path: /usr/local/bin/clisati"
        line = f"package_script_service: ./preinstall: Clisati Installer: {expected}"
        pkg.check_refusal(1, line + "\ninstaller: failed", expected)
        for code, output in ((0, line), (-9, line), (1, "installer: failed"), (1, expected),
                             (1, line + "-other"), (1, line + "\nClisati Installer: another reason")):
            with self.assertRaises(ValueError):
                pkg.check_refusal(code, output, expected)

    def test_absence_includes_dangling_links(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "link"
            pkg.absent(path)
            path.symlink_to("missing")
            with self.assertRaises(ValueError):
                pkg.absent(path)

    def test_removal_requires_preflight_and_verified_absence(self):
        for failure in ("verify", "absence", None):
            campaign = Mock(packages={"1.0.1": self.product})
            with patch.object(pkg, "verify_install") as verify, patch.object(pkg, "absent") as absent, \
                    patch.object(pkg, "no_receipt") as no_receipt:
                if failure:
                    (verify if failure == "verify" else absent).side_effect = ValueError()
                    with self.assertRaises(ValueError):
                        pkg.Campaign.remove(campaign, self.product)
                    no_receipt.assert_not_called()
                else:
                    pkg.Campaign.remove(campaign, self.product)
                    no_receipt.assert_called_once()
                calls = [] if failure == "verify" else [call("/bin/rm", path) for path in pkg.FILES]
                if not failure:
                    calls.append(call(*pkg.PKGUTIL, "--forget", pkg.IDENTIFIER))
                self.assertEqual(campaign.root.call_args_list, calls)

    def test_unsafe_prefix_blocks_historical_install_even_if_binary_is_free(self):
        campaign = Mock(target="darwin_amd64")
        reason = "Path is not owned by root: /usr/local/bin"
        check = subprocess.CompletedProcess([], 1, stderr=f"Clisati Installer: {reason}\n")
        with patch.object(pkg, "guard", return_value=check), patch.object(pkg, "topology"), \
                patch.object(pkg, "absent"), patch.object(pkg, "no_receipt"), patch.object(pkg, "PARENTS", (pkg.BINARY.parent,)), \
                patch.object(os.path, "lexists", return_value=False), self.assertRaisesRegex(RuntimeError, "no trusted"):
            pkg.Campaign.qualify(campaign, self.product)
        campaign.install.assert_not_called()
        campaign.reject.assert_called_once_with(campaign.snapshot, reason)
        campaign.cask.assert_called_once_with(reason)

    def test_refusal_cannot_change_a_protected_path(self):
        campaign = Mock()
        with patch.object(pkg, "state", side_effect=[1]*6 + [1]*5 + [2]), self.assertRaisesRegex(ValueError, "changed"):
            pkg.Campaign.reject(campaign, self.product, "expected refusal")

    def test_source_mismatch_stops_before_packaging(self):
        with patch.object(inputs.reference, "check_checkout", side_effect=ValueError("unexpected source")), \
                patch.object(subprocess, "run") as tool, self.assertRaisesRegex(ValueError, "unexpected source"):
            inputs.recipes(Path("unused"), Path("unused"))
        tool.assert_not_called()


if __name__ == "__main__":
    unittest.main()
