"""Synthetic fixtures only. No network, keychain, Apple client or signing identity."""

import base64
import contextlib
import hashlib
import io
import json
import tarfile
import shutil
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import apple_ci as ci
import apple_runner as runner


SHA = "a" * 40
OTHER = "b" * 40
APP, INSTALLER, TEAM = "C" * 40, "D" * 40, "A123456789"
IDENTITIES = f'''  1) {APP} "Developer ID Application: Fixture ({TEAM})"
  2) {INSTALLER} "Developer ID Installer: Fixture ({TEAM})"
     2 valid identities found
'''
ENV = dict(GITHUB_REPOSITORY="benabot/clisati", GITHUB_EVENT_NAME="push", GITHUB_REF="refs/heads/dev",
           GITHUB_SHA=SHA, GITHUB_RUN_ATTEMPT="1", GITHUB_REF_PROTECTED="true",
           MODE="sign", GITHUB_JOB="sign", GITHUB_WORKFLOW_SHA=SHA,
           GITHUB_WORKFLOW_REF="benabot/clisati/.github/workflows/apple-distribution.yml@refs/heads/dev",
           APPROVED=SHA, CONFIRMED=SHA, RUNNER_ENVIRONMENT="github-hosted")
EVENT = dict(repository=dict(full_name="benabot/clisati", fork=False), ref=ENV["GITHUB_REF"],
             after=SHA, deleted=False, forced=False)
FLOW = (ci.ROOT / ".github/workflows/apple-distribution.yml").read_text()


class GuardTests(unittest.TestCase):
    def test_denials(self):
        ci.authorize(ENV, EVENT, SHA, SHA, True)
        for key, values in dict(APPROVED=[None, "", "a", SHA.upper(), OTHER], CONFIRMED=[None, "", OTHER],
                                GITHUB_REF=["refs/heads/main", "refs/tags/dev"], GITHUB_REPOSITORY=["fork/clisati"],
                                GITHUB_EVENT_NAME=["pull_request", "workflow_run", "workflow_dispatch"],
                                GITHUB_REF_PROTECTED=["false"], RUNNER_ENVIRONMENT=["self-hosted"],
                                GITHUB_WORKFLOW_SHA=[None, OTHER], MODE=[None, "", "SIGN", "prevalidate", "other"],
                                GITHUB_WORKFLOW_REF=[None, ENV["GITHUB_WORKFLOW_REF"].replace("dev", "main"),
                                                     ENV["GITHUB_WORKFLOW_REF"].replace("apple-distribution", "other")],
                                GITHUB_RUN_ATTEMPT=["2"]).items():
            for value in values:
                env = ENV | {key: value}
                if value is None:
                    del env[key]
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    ci.authorize(env, EVENT, SHA, SHA, True)
        for updates in (dict(forced=True), dict(deleted=True), dict(after=OTHER),
                        dict(repository=dict(full_name="benabot/clisati", fork=True))):
            with self.assertRaises(ValueError):
                ci.authorize(ENV, EVENT | updates, SHA, SHA, True)
        for head, tip in ((OTHER, SHA), (SHA, OTHER)):
            with self.assertRaises(ValueError):
                ci.authorize(ENV, EVENT, head, tip, True)

    def test_opaque_tokens_are_ignored(self):
        for size in (40, 520, 1024):
            token = "ghs_" + ("Z" * (size - 6)) + ".."
            env = ENV | {"GITHUB_TOKEN": token}
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                ci.authorize(env, EVENT, SHA, SHA, True)
            self.assertEqual(env["GITHUB_TOKEN"], token)
            self.assertEqual(output.getvalue(), "")
        self.assertNotRegex(FLOW, r"(?i)ghs_|github.token|gh_token|stateless-s2s|add-mask|authorization:")

    def test_workflow_boundaries(self):
        build, tail = FLOW.split("\n  sign:\n")
        sign, tail = tail.split("\n  qualify:\n")
        qualify, attest = tail.split("\n  attest:\n")
        self.assertNotRegex(FLOW, r"pull_request|workflow_run|workflow_dispatch|contents: write|set -x|GITHUB_ENV")
        self.assertNotIn("secrets.", build + qualify + attest)
        self.assertEqual(sign.count("secrets."), 5)
        self.assertEqual(FLOW.count("environment: apple-signing"), 2)
        self.assertIn("environment: apple-signing", sign)
        self.assertIn("vars.APPLE_SIGNING_CONFIRMED_SHA", sign)
        self.assertIn("if: always()", sign)
        self.assertLess(sign.index("apple_ci.py prepare"), sign.index("secrets."))
        self.assertLess(sign.index("if: always()"), sign.index("actions/upload-artifact"))
        self.assertNotIn(": write", build + sign + qualify)
        self.assertIn("needs: [build, sign, qualify]", attest)
        self.assertIn("subject-checksums:", attest)
        self.assertNotIn("checkout@", attest)
        self.assertEqual(FLOW.count("persist-credentials: false"), FLOW.count("actions/checkout@"))
        for action in re.findall(r"uses: (\S+)", FLOW):
            self.assertRegex(action, r"@[a-f0-9]{40}$")
        self.assertEqual(FLOW.count("artifact-ids:"), 4)
        self.assertNotRegex(FLOW, r"run-id:|pattern:|path:.*\*")
        for line in sign.split("uses: actions/upload-artifact@")[1].splitlines():
            if "runner.temp" in line:
                self.assertRegex(line, r"/apple/final/(checksums\.txt|tickets\.json|clisati_.*\.(tar\.gz|pkg))$")

    def test_transfer(self):
        version = ci.snapshot_version(SHA)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            for name in ci.names(version, False):
                (path / name).write_bytes(b"fixture")
            expected = ci.fingerprint(ci.manifest(path, version, False))
            with patch.dict(os.environ, EXPECTED=expected):
                ci.check_transfer(path, version, False)
                with self.assertRaises(ValueError):
                    ci.check_transfer(path, ci.snapshot_version(OTHER), False)
                (path / ci.names(version, False)[0]).write_bytes(b"changed")
                with self.assertRaises(ValueError):
                    ci.check_transfer(path, version, False)

    def test_native_mismatch_stops_qualification(self):
        with patch.object(ci.qualify.platform, "machine", return_value="arm64"):
            with self.assertRaisesRegex(ValueError, "runner target differs"):
                ci.native(None, SHA, ci.snapshot_version(SHA), "darwin_amd64", None)

    def test_signed_transfer_rejects_rewritten_manifest_and_extra_files(self):
        version = ci.snapshot_version(SHA)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            files = ci.names(version, True)
            for name in files + ["tickets.json"]:
                (path / name).write_bytes(b"fixture")

            def rehash():
                (path / "checksums.txt").write_text("".join(
                    f"{ci.digest(path / name)}  {name}\n" for name in files))

            rehash()
            expected = ci.fingerprint(ci.manifest(path, version, True))
            with patch.dict(os.environ, EXPECTED=expected):
                ci.check_transfer(path, version, True)
                (path / files[-1]).write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "checksums"):
                    ci.check_transfer(path, version, True)
                rehash()
                with self.assertRaisesRegex(ValueError, "producing job"):
                    ci.check_transfer(path, version, True)
                (path / "unexpected").touch()
                with self.assertRaisesRegex(ValueError, "file set"):
                    ci.manifest(path, version, True)


class CredentialsTests(unittest.TestCase):
    def test_identity(self):
        runner.check_identities(IDENTITIES, APP, INSTALLER, TEAM)
        for args in ((INSTALLER, APP, TEAM), (APP, INSTALLER, "B123456789"), (SHA.upper(), INSTALLER, TEAM)):
            with self.assertRaises(ValueError):
                runner.check_identities(IDENTITIES, *args)

    def test_missing_secret(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(runner, "security") as tool:
            with self.assertRaises(ValueError):
                runner.sign(Path("."))
            with self.assertRaises(ValueError):
                runner.notarize(Path("."))
            tool.assert_not_called()

    def test_failed_signing_restores_search_list(self):
        def fake(*args):
            if args[0] == "create-keychain":
                args[-1].touch()
            if args[0] == "delete-keychain":
                args[-1].unlink()
            if args[0] == "find-identity":
                return IDENTITIES
            return '"fixture path"\n'

        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp).resolve() / "apple"
            work.mkdir(mode=0o700)
            env = ENV | dict(RUNNER_TEMP=temp, APPLE_TEAM_ID=TEAM, APPLE_APPLICATION_CERT_SHA1=APP,
                             APPLE_INSTALLER_CERT_SHA1=INSTALLER)
            for role in ("APPLICATION", "INSTALLER"):
                env[f"APPLE_{role}_P12_BASE64"] = base64.b64encode(b"fixture").decode()
                env[f"APPLE_{role}_P12_PASSWORD"] = role
            with patch.dict(os.environ, env, clear=True), patch.object(sys, "platform", "darwin"), \
                    patch.object(runner, "security", side_effect=fake) as tool, \
                    patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "fixture")) as script:
                with self.assertRaises(subprocess.CalledProcessError):
                    runner.main("sign")
                script.assert_called_once()
                self.assertEqual(tool.call_args.args, ("list-keychains", "-d", "user", "-s", "fixture path"))
                self.assertFalse(any("-A" in call.args for call in tool.call_args_list))
                runner.cleanup(work)
                self.assertEqual(list(work.iterdir()), [])


    def test_failed_cleanup_fails_sign_step(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "apple").mkdir(mode=0o700)
            with patch.dict(os.environ, ENV | dict(RUNNER_TEMP=temp), clear=True), \
                    patch.object(sys, "platform", "darwin"), patch.object(runner, "sign") as sign, \
                    patch.object(runner, "cleanup", side_effect=RuntimeError("cleanup failed")):
                with self.assertRaisesRegex(RuntimeError, "cleanup failed"):
                    runner.main("sign")
                sign.assert_called_once()

    def test_cleanup_retries_every_operation(self):
        names = ["application.bundle", "installer.bundle", "notary.p8"]
        for failed in names + ["delete-keychain", "list-keychains", "retained", "all"]:
            with self.subTest(failed=failed), tempfile.TemporaryDirectory() as temp:
                work = Path(temp)
                chain, saved = work / "signing.keychain-db", work / "search-list"
                chain.touch()
                saved.write_text('"fixture path"')
                for name in names:
                    (work / name).touch()

                unlink = Path.unlink

                def remove(path, **kwargs):
                    if path.name == failed or failed == "all":
                        raise PermissionError("private diagnostic")
                    unlink(path, **kwargs)

                def security(operation, *args):
                    if operation == failed or failed == "all":
                        raise RuntimeError("private diagnostic")
                    if operation == "delete-keychain":
                        if failed != "retained":
                            chain.unlink()
                    else:
                        self.assertEqual(args, ("-d", "user", "-s", "fixture path"))

                with patch.dict(os.environ, {}, clear=True), patch.object(runner, "security", side_effect=security) as tool:
                    with patch.object(Path, "unlink", remove):
                        for _ in range(2):
                            with self.assertRaises(RuntimeError) as error:
                                runner.cleanup(work)
                            self.assertNotIn("private diagnostic", str(error.exception))
                    self.assertEqual([c.args[0] for c in tool.call_args_list[:2]], ["delete-keychain", "list-keychains"])
                    self.assertEqual(chain.exists(), failed in ("all", "delete-keychain", "retained"))
                    self.assertEqual(saved.exists(), failed in ("all", "list-keychains"))
                    for name in names:
                        self.assertEqual((work / name).exists(), failed in ("all", name))
                    tool.side_effect = lambda operation, *args: chain.unlink() if operation == "delete-keychain" else None
                    runner.cleanup(work)
                    runner.cleanup(work)
                    self.assertFalse(list(work.iterdir()))


class WorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # The hosted Ubuntu image and macOS both ship Ruby with the YAML standard library.
        cls.jobs = json.loads(subprocess.check_output(
            ["ruby", "-ryaml", "-rjson", "-e", 'puts JSON.generate(YAML.safe_load(STDIN.read).fetch("jobs"))'],
            input=FLOW, text=True))

    def test_exclusive_jobs(self):
        jobs = self.jobs
        self.assertEqual(set(jobs), {"build", "prevalidate", "sign", "qualify", "attest"})
        pre, sign = jobs["prevalidate"], jobs["sign"]
        for mode in ("prevalidate", "sign"):
            job = jobs[mode]
            self.assertEqual(job["needs"], "build")
            self.assertEqual(job["environment"], "apple-signing")
            self.assertEqual(job["permissions"], {"contents": "read"})
            self.assertEqual(job["env"]["MODE"], "${{ needs.build.outputs.mode }}")
            self.assertNotIn("||", job["if"])
            for source in ("needs.build.outputs.mode", "vars.APPLE_SIGNING_MODE"):
                self.assertIn(f"{source} == '{mode}'", job["if"].split(" && "))
            ci.authorize(ENV | dict(MODE=mode, GITHUB_JOB=mode), EVENT, SHA, SHA, True)
        shared = pre["steps"][:-1]
        self.assertEqual(shared, sign["steps"][:len(shared)])
        self.assertEqual(shared[-1]["env"]["CONFIRMED"], "${{ vars.APPLE_SIGNING_CONFIRMED_SHA }}")
        self.assertIn("PREVALIDATION SANS SECRETS", pre["steps"][-1]["run"])
        self.assertNotRegex(json.dumps(pre), r"secrets\.|apple_runner|apple-notarize|actions/attest|upload-artifact")
        private = [i for i, step in enumerate(sign["steps"]) if "secrets." in json.dumps(step)]
        self.assertEqual(private, [len(shared), len(shared) + 2])
        self.assertIn("apple_ci.py recheck", sign["steps"][private[0] + 1]["run"])
        for step in sign["steps"][len(shared) - 1:private[-1] + 1]:
            self.assertNotIn("continue-on-error", step)
            self.assertNotIn("if", step)
        self.assertIn("apple-pending-qualification-", sign["steps"][-1]["with"]["name"])

    def test_macos_jobs_provision_go_before_binary_checks(self):
        for job, command in (("prevalidate", "prepare"), ("sign", "prepare"), ("qualify", "qualify")):
            with self.subTest(job=job):
                steps = self.jobs[job]["steps"]
                setup_steps = [i for i, step in enumerate(steps)
                               if step.get("uses", "").startswith("actions/setup-go@")]
                self.assertEqual(len(setup_steps), 1)
                setup_index = setup_steps[0]
                self.assertEqual(steps[setup_index]["uses"],
                                 "actions/setup-go@d8cbb8045d7f43706b9177cceb36c1f91a6644d5")
                self.assertEqual(steps[setup_index]["with"], {"go-version": "1.27.5", "cache": False})
                self.assertNotIn("if", steps[setup_index])
                self.assertNotIn("continue-on-error", steps[setup_index])

                version_check = 'test "$(go env GOVERSION)" = go1.27.5'
                binary_check = f"python3 -B .github/scripts/apple_ci.py {command}"
                check_steps = [i for i, step in enumerate(steps) if binary_check in step.get("run", "")]
                self.assertEqual(len(check_steps), 1)
                check_index = check_steps[0]
                self.assertLess(setup_index, check_index)
                commands = steps[check_index]["run"].splitlines()
                self.assertIn(version_check, commands)
                self.assertLess(commands.index(version_check), commands.index(binary_check))
                for i, step in enumerate(steps):
                    if "secrets." in json.dumps(step):
                        self.assertLess(check_index, i)

    def test_no_private_path_in_prevalidation(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "apple").mkdir(mode=0o700)
            env = ENV | dict(MODE="prevalidate", GITHUB_JOB="prevalidate", RUNNER_TEMP=temp)
            for name in re.findall(r"secrets\.(APPLE_\w+)", FLOW):
                env[name] = "c3ludGhldGlj"
            with patch.dict(os.environ, env, clear=True), patch.object(sys, "platform", "darwin"), \
                    patch.object(runner, "sign") as sign, patch.object(runner, "notarize") as notary:
                for action in ("sign", "notarize"):
                    with self.assertRaisesRegex(ValueError, "signing context"):
                        runner.main(action)
                sign.assert_not_called()
                notary.assert_not_called()

    def test_pre_submission_refuses_moved_dev(self):
        with patch.dict(os.environ, ENV | dict(GITHUB_EVENT_PATH="fixture", RUNNER_TEMP="fixture"), clear=True), \
                patch.object(Path, "read_text", return_value=json.dumps(EVENT)), \
                patch.object(subprocess, "check_output", side_effect=[SHA, b"", OTHER]):
            with self.assertRaisesRegex(ValueError, "unauthorized SHA"):
                ci.main("recheck")

    def test_preparation_refreshes_tip(self):
        for mode, tip in (("prevalidate", SHA), ("prevalidate", OTHER), ("sign", OTHER)):
            with self.subTest(mode=mode, tip=tip), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                event = root / "push.json"
                event.write_text(json.dumps(EVENT))
                env = ENV | dict(GITHUB_JOB=mode, MODE=mode, GITHUB_EVENT_PATH=str(event), APPLE_TEAM_ID=TEAM,
                                 APPLE_APPLICATION_CERT_SHA1=APP, APPLE_INSTALLER_CERT_SHA1=INSTALLER)
                if mode == "sign":
                    env.update(APPLE_NOTARY_KEY_ID=TEAM, APPLE_NOTARY_ISSUER_ID="11111111-2222-3333-4444-555555555555")
                version = ci.snapshot_version(SHA)
                sums = dict.fromkeys(ci.names(version, False), "fixture")
                with patch.dict(os.environ, env, clear=True), patch.object(ci, "check_transfer", return_value=sums), \
                        patch.object(ci, "extract"), patch.object(ci, "verify_binary") as verify, \
                        patch.object(ci, "digest", return_value=ci.G2), patch.object(subprocess, "run"), \
                        patch.object(subprocess, "check_output", side_effect=[SHA, b"", SHA, SHA, b"", tip]):
                    if tip == SHA:
                        ci.prepare(root, SHA, version)
                        self.assertEqual((root / "apple/version").read_text().strip(), version)
                    else:
                        with self.assertRaisesRegex(ValueError, "unauthorized SHA"):
                            ci.prepare(root, SHA, version)
                    self.assertEqual(verify.call_count, 2)

    def test_attestation_requires_both_native_jobs(self):
        q, a = self.jobs["qualify"], self.jobs["attest"]
        self.assertEqual(q["needs"], "sign")
        self.assertEqual(q["strategy"]["matrix"]["include"], [
            dict(target="darwin_arm64", runner="macos-15"), dict(target="darwin_amd64", runner="macos-15-intel")])
        self.assertEqual(a["needs"], ["build", "sign", "qualify"])
        self.assertEqual(a["if"], "success() && needs.build.outputs.mode == 'sign' && needs.qualify.result == 'success'")
        self.assertTrue(a["steps"][-2]["uses"].startswith("actions/attest@"))
        self.assertIn("GITHUB_STEP_SUMMARY", a["steps"][-1]["run"])
        for job in ("build", "sign", "qualify"):
            self.assertNotIn("GITHUB_STEP_SUMMARY", json.dumps(self.jobs[job]))
        for block in (q, *q["steps"], *a["steps"]):
            self.assertNotIn("continue-on-error", block)
            if block is not q:
                self.assertNotIn("if", block)

    def test_native_paths(self):
        version = ci.snapshot_version(SHA)
        for target in ("darwin_arm64", "darwin_amd64"):
            for failure in (False, True):
                with self.subTest(target=target, failure=failure), tempfile.TemporaryDirectory() as temp:
                    root = Path(temp)
                    ticket = dict(status="Accepted", issues=0)
                    (root / "tickets.json").write_text(json.dumps(dict(zip=ticket, pkg=ticket)))
                    with patch.object(ci.qualify, "verify_native") as native, \
                            patch.object(ci, "check_transfer", return_value={ci.archive_name(version, target): "fixture"}), \
                            patch.object(ci, "extract", return_value=root / "thin"), patch.object(ci, "verify_binary"), \
                            patch.object(ci, "verify_code") as code, patch.object(ci, "identities", return_value=(APP, INSTALLER, TEAM)), \
                            patch.object(subprocess, "run") as tool, patch.object(ci.qualify, "offline") as offline, \
                            patch.object(ci.qualify, "check_shells") as shells:
                        tool.return_value.stderr = "source=Notarized Developer ID"
                        if failure:
                            offline.side_effect = RuntimeError("qualification failed")
                            with self.assertRaisesRegex(RuntimeError, "qualification failed"):
                                ci.native(root, SHA, version, target, root)
                            shells.assert_not_called()
                        else:
                            ci.native(root, SHA, version, target, root)
                            self.assertEqual(offline.call_count, 2)
                            shells.assert_called_once()
                        native.assert_called_once_with(target)
                        self.assertEqual([c.args[1] for c in code.call_args_list],
                                         [[ci.ARCHS[target.split("_")[1]]], ["arm64", "x86_64"]])


class InstallerTests(unittest.TestCase):
    def test_pinned_workflow(self):
        self.assertNotIn("goreleaser/goreleaser-action", FLOW)
        self.assertIn('tool="$RUNNER_TEMP/apple-tools/goreleaser"', FLOW)
        self.assertLess(FLOW.index("apple_ci.py install"), FLOW.index('"$tool" check'))
        self.assertIn('"$tool" release --snapshot', FLOW)
        self.assertRegex(ci.GORELEASER_SHA256, "^[a-f0-9]{64}$")

    def test_archive_before_execution(self):
        stream = io.BytesIO()
        with tarfile.open(fileobj=stream, mode="w:gz") as tar:
            info = tarfile.TarInfo("goreleaser")
            info.size = 4
            tar.addfile(info, io.BytesIO(b"fake"))
        data = stream.getvalue()
        pin = hashlib.sha256(data).hexdigest()
        for case in ("ok", "altered", "unavailable", "missing", "invalid", "version"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temp:
                def fetch(args, check):
                    self.assertEqual(args[-1], ci.GORELEASER_URL)
                    if case == "unavailable":
                        raise subprocess.CalledProcessError(22, "curl")
                    args[-2].write_bytes(data + (b"!" if case == "altered" else b""))

                digest = {"missing": "", "invalid": "z" * 64}.get(case, pin)
                version = "GitVersion: 2.20.6" if case != "version" else "GitVersion: 2.20.5"
                with patch.object(ci, "GORELEASER_SHA256", digest), patch.object(subprocess, "run", side_effect=fetch), \
                        patch.object(subprocess, "check_output", return_value=version) as command:
                    if case == "ok":
                        ci.install_goreleaser(Path(temp))
                    else:
                        with self.assertRaises((ValueError, subprocess.CalledProcessError)):
                            ci.install_goreleaser(Path(temp))
                    binary = Path(temp) / "apple-tools/goreleaser"
                    if case in ("ok", "version"):
                        command.assert_called_once_with([binary, "--version"], text=True)
                        self.assertEqual(binary.read_bytes(), b"fake")
                    else:
                        self.assertFalse(binary.exists())
                        command.assert_not_called()


class PayloadTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "expanded"
        self.component = self.root / "component.pkg"
        self.payload = self.component / "Payload"
        self.payload.mkdir(parents=True)
        self.payload.chmod(0o755)
        identifier = "io.github.benabot.clisati"
        (self.root / "Distribution").write_text(
            f'<installer-gui-script><options require-scripts="false"/><pkg-ref id="{identifier}">'
            '#component.pkg</pkg-ref></installer-gui-script>')
        (self.component / "PackageInfo").write_text(
            f'<pkg-info identifier="{identifier}" version="0.0.0" install-location="/usr/local"/>')
        (self.component / "Bom").touch()
        self.rows = [".\t40755\t0\t0\t\t"]
        for path in ("bin", "share", "share/doc", "share/doc/clisati"):
            (self.payload / path).mkdir()
            (self.payload / path).chmod(0o755)
            self.rows.append(f"./{path}\t40755\t0\t0\t\t")
        for path in ("bin/clisati", "share/doc/clisati/LICENSE", "share/doc/clisati/THIRD_PARTY_NOTICES.md"):
            mode = "755" if path == "bin/clisati" else "644"
            (self.payload / path).write_bytes(b"x")
            (self.payload / path).chmod(int(mode, 8))
            self.rows.append(f"./{path}\t100{mode}\t0\t0\t1\t1")

    def verify(self, rows, valid=False):
        result = subprocess.run([sys.executable, "-I", "-B", ci.ROOT / "scripts/apple-payload.py", self.root],
                                input="\n".join(rows), text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, valid, result.stderr)
        if not valid:
            self.assertIn("Unexpected Installer", result.stderr)

    def test_exact_bom(self):
        self.verify(self.rows, True)
        metadata = "./bin/._clisati\t100755\t0\t0\t0\t0"
        self.verify(self.rows + [metadata], True)
        for extra in ("./bin/extra\t100644\t0\t0\t0\t0", "./bin/._fixture\t100755\t99\t99\t0\t0",
                      metadata[:-1] + "1", self.rows[-1]):
            self.verify(self.rows + [extra])
        self.verify(self.rows[:-1])
        for old, new in (("share/doc/clisati/LICENSE", "wrong/LICENSE"), ("100755", "100777"),
                         ("100755", "120755"), ("\t0\t0\t", "\t99\t0\t"), ("\t0\t0\t", "\t0\t99\t")):
            self.verify([row.replace(old, new) for row in self.rows])

    def test_extracted_tree(self):
        for extra in (self.root / "second.pkg", self.component / "Scripts", self.payload / "bin/._clisati"):
            extra.touch()
            self.verify(self.rows)
            extra.unlink()
        item = self.payload / "bin/clisati"
        item.chmod(0o644)
        self.verify(self.rows)
        item.chmod(0o755)
        os.link(item, self.root.parent / "hardlink")
        try:
            self.verify(self.rows)
        finally:
            (self.root.parent / "hardlink").unlink()
        item.unlink()
        item.symlink_to(self.payload / "share/doc/clisati/LICENSE")
        self.verify(self.rows)


class NotaryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.work = root / "apple"
        self.work.mkdir()
        self.version = ci.snapshot_version(SHA)
        (self.work / "version").write_text(self.version)
        lines = []
        for name in ("submission.zip", "submission.pkg", "signed/arm64/clisati",
                     "signed/amd64/clisati", "universal/clisati", "LICENSE", "THIRD_PARTY_NOTICES.md", "README.md"):
            path = self.work / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(name.encode())
            lines.append(f"{ci.digest(path)}  {name}\n")
        (self.work / "inputs.sha256").write_text("".join(lines))
        self.env = dict(PATH=f"{root}:/usr/bin:/bin", RUNNER_TEMP=str(root), APPLE_NOTARY_KEY_ID="FIXTURE",
                        APPLE_NOTARY_ISSUER_ID="FIXTURE")
        self.ids = {"zip": "11111111-2222-3333-4444-555555555555", "pkg": "22222222-3333-4444-5555-666666666666"}
        self.logs = {}
        for kind, uuid in self.ids.items():
            (self.work / f"{kind}.id").write_text(uuid)
            entries = []
            for arch, cpu in ci.ARCHS.items():
                path = (f"submission.zip/{arch}/clisati" if kind == "zip" else
                        "submission.pkg/component.pkg Contents/Payload/usr/local/bin/clisati")
                cdhash = hashlib.sha256(f"{kind}-{cpu}".encode()).hexdigest()[:40]
                (self.work / f"{kind}-{cpu}.hash").write_text(cdhash)
                entries.append(dict(arch=cpu, cdhash=cdhash, path=path))
            self.logs[kind] = dict(status="Accepted", jobId=uuid, sha256=ci.digest(self.work / f"submission.{kind}"),
                                   issues=None, ticketContents=entries)
            self.log(kind)
        self.script = ci.ROOT / "scripts/apple-notarize.sh"
        # GNU tar lacks bsdtar's owner-name and macOS metadata flags.
        if sys.platform == "linux":
            portable = self.script.read_text().replace("--uid 0 --gid 0 --uname root --gname root",
                                                        "--owner=root --group=root")
            self.script = root / "portable.sh"
            self.script.write_text(portable.replace("--no-mac-metadata", ""))
        for tool, body in {
            "uname": "echo Darwin",
            "plutil": 'cat "$6"',
            "pkgutil": '[[ $1 == --check-signature ]]',
            "spctl": '[[ $1 == --assess ]]',
            "codesign": r'''
[[ $1 == --verify ]] && exit 0
kind=zip
[[ ${!#} != universal/clisati ]] || kind=pkg
echo "CDHash=$(cat "$kind-$3.hash")" >&2''',
            "xcrun": r'''
echo "$1 $2" >> calls
echo "private diagnostic" >&2
case "$1 $2" in
  "notarytool submit") kind=${9#submission.}; cat "$kind.id" ;;
  "notarytool wait") [[ $STATUS != timeout ]] || exit 1; echo "$STATUS" ;;
  "notarytool info") echo 'In Progress' ;;
  "notarytool log")
    for kind in zip pkg; do
      if [[ $9 == "$(cat "$kind.id")" ]]; then cat "$kind.json"; exit; fi
    done
    exit 98 ;;
  "stapler staple")
    [[ $3 == *.pkg ]] || exit 97
    [[ $STAPLE == ok ]] || exit 23
    printf ticket >> "$3" ;;
  "stapler validate") [[ $3 == *.pkg && $(cat "$3") == submission.pkgticket ]] ;;
  *) exit 99 ;;
esac''',
        }.items():
            path = root / tool
            path.write_text("#!/bin/bash\n" + body + "\n")
            path.chmod(0o700)

    def log(self, kind, **updates):
        (self.work / f"{kind}.json").write_text(json.dumps(self.logs[kind] | updates))

    def invoke(self, status="Accepted", success=False):
        (self.work / "notary.p8").write_bytes(b"fixture")
        result = subprocess.run(["/bin/bash", self.script, self.work, "--ci"],
                                env=self.env | {"STATUS": status, "STAPLE": "ok" if success else "fail"},
                                capture_output=True, timeout=15, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        self.assertNotIn("private diagnostic", result.stderr + result.stdout)
        self.assertEqual((self.work / "final").exists(), success)
        self.assertFalse((self.work / ".notary-lock").exists())
        self.assertFalse((self.work / "notary.p8").exists())
        return result

    def test_denied_pending_timeout_and_resume(self):
        for status in ("Invalid", "Rejected", "In Progress", "timeout"):
            result = self.invoke(status)
            self.assertIn("Notarization incomplete", result.stderr)
        calls = (self.work / "calls").read_text()
        self.assertEqual(calls.count("notarytool submit"), 2)
        self.assertEqual(calls.count("notarytool info"), 2)
        self.assertNotIn("stapler", calls)

    def test_log_and_stapling_fail_closed(self):
        for kind in ("zip", "pkg"):
            other = "zip" if kind == "pkg" else "pkg"
            entries = self.logs[kind]["ticketContents"]
            for change, reason in [
                (dict(issues=[{"severity": "warning"}]), "reported issues"),
                (dict(sha256="0" * 64), "Unmatched Apple log"),
                (dict(jobId=self.ids[other]), "Unmatched Apple log"),
                (dict(status="Invalid"), "Unmatched Apple log"),
                (dict(ticketContents=entries[:1]), "Missing Apple ticket"),
                (dict(ticketContents=[entries[0], entries[1] | dict(cdhash=entries[0]["cdhash"])]), "Missing Apple ticket")
            ]:
                self.log(kind, **change)
                self.assertIn(reason, self.invoke().stderr)
            self.log(kind)
        self.log("zip", **self.logs["pkg"])
        self.log("pkg", **self.logs["zip"])
        self.assertIn("Unmatched Apple log", self.invoke().stderr)
        self.log("zip")
        self.log("pkg")
        self.assertEqual(self.invoke().returncode, 23)
        self.assertEqual((self.work / "calls").read_text().count("stapler staple"), 1)

    def test_candidate_uses_the_same_notary_and_stapling_path(self):
        self.version = "v1.0.0-rc.1"
        (self.work / "version").write_text(self.version)
        self.env.update(GITHUB_REF="refs/tags/" + self.version, GITHUB_WORKSPACE=str(ci.ROOT))
        self.test_success_and_final_checksums()

    def test_success_and_final_checksums(self):
        self.invoke(success=True)
        calls = (self.work / "calls").read_text().splitlines()
        self.assertEqual([x for x in calls if x.startswith("stapler")], ["stapler staple", "stapler validate"])
        final = self.work / "final"
        shutil.copyfile(self.work / "tickets.json", final / "tickets.json")
        self.assertEqual((final / ci.names(self.version, True)[-1]).read_bytes(), b"submission.pkgticket")
        ci.manifest(final, self.version, True)
        tickets = json.loads((final / "tickets.json").read_text())
        for kind, uuid in self.ids.items():
            self.assertEqual(tickets[kind]["uuid"], uuid)
            self.assertEqual(tickets[kind]["sha256"], self.logs[kind]["sha256"])
        for arch in ci.ARCHS:
            with tarfile.open(final / ci.archive_name(self.version, "darwin_" + arch)) as archive:
                self.assertEqual(archive.extractfile("clisati").read(), f"signed/{arch}/clisati".encode())


if __name__ == "__main__":
    unittest.main()
