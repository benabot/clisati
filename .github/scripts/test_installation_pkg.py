"""Non-privileged tests of the Installer job and its evidence requirements."""

import errno
import io
import json
import os
import plistlib
import stat
import subprocess
import tempfile
import unittest
import uuid
import xml.etree.ElementTree as ET
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, call, patch

import installation_apfs as apfs
import installation_pkg as pkg
import installation_pkg_reference as inputs


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        sha = "b" * 40
        self.env = {"GITHUB_REPOSITORY": apfs.REPOSITORY, "GITHUB_REPOSITORY_ID": str(apfs.REPOSITORY_ID),
                        "GITHUB_ACTIONS": "true", "GITHUB_EVENT_NAME": "push", "GITHUB_JOB": "pkg", "CAMPAIGN": "pkg",
                        "GITHUB_REF": apfs.REF, "GITHUB_RUN_ATTEMPT": "1", "GITHUB_SHA": sha, "APPROVED_SHA": sha,
                        "GITHUB_WORKFLOW_SHA": sha, "RUNNER_ENVIRONMENT": "github-hosted", "RUNNER_OS": "macOS",
                        "GITHUB_WORKFLOW_REF": f"{apfs.REPOSITORY}/.github/workflows/installation-qualification.yml@{apfs.REF}"}
        self.event = {"repository": {"full_name": apfs.REPOSITORY, "id": apfs.REPOSITORY_ID, "fork": False},
                          "after": sha, "ref": apfs.REF, "forced": False, "deleted": False}

    def test_only_exact_authorized_job(self):
        for target, arch in apfs.ARCH.items():
            env = self.env | {"P53_TARGET": target, "RUNNER_ARCH": arch}
            apfs.authorize(env, self.event, target)
            for key, wrong in {"GITHUB_REF": "refs/heads/dev", "GITHUB_REPOSITORY": "fork/clisati",
                                   "GITHUB_REPOSITORY_ID": "1", "GITHUB_RUN_ATTEMPT": "2", "GITHUB_JOB": "macos",
                                   "GITHUB_EVENT_NAME": "workflow_dispatch", "APPROVED_SHA": "a"*40, "CAMPAIGN": "linux",
                                   "GITHUB_WORKFLOW_SHA": "c"*40, "GITHUB_WORKFLOW_REF": "other", "GITHUB_ACTIONS": "",
                                   "RUNNER_ENVIRONMENT": "self-hosted", "RUNNER_OS": "Linux", "RUNNER_ARCH": "other"}.items():
                with self.subTest(key=key), self.assertRaises(ValueError):
                    apfs.authorize(env | {key: wrong}, self.event, target)
            for key in env:
                with self.subTest(missing=key), self.assertRaises(ValueError):
                    apfs.authorize({k: v for k, v in env.items() if k != key}, self.event, target)
            for change in ({"forced": True}, {"deleted": True}, {"after": "c"*40}, {"ref": "refs/heads/dev"},
                           {"repository": self.event["repository"] | {"fork": True}}):
                with self.assertRaises(ValueError):
                    apfs.authorize(env, self.event | change, target)

    def test_local_execution_never_reaches_privileged_tool(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(subprocess, "run") as tool:
            with self.assertRaises(ValueError):
                apfs.runner()
            with self.assertRaises(ValueError):
                pkg.Campaign.root(Mock(), "synthetic")
            with self.assertRaises(ValueError), apfs.isolated_volume(Mock()):
                self.fail("unexpected local image")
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
            prefix, ref = (("P54", "refs/heads/build/p54-debian") if name == "deb"
                           else ("P53", apfs.JOB_REFS.get(name, apfs.REF)))
            conditions = job["if"].split(" && ")
            with self.subTest(job=name):
                self.assertIn(f"github.ref == '{ref}'", conditions)
                self.assertIn(f"vars.{prefix}_QUALIFICATION_CAMPAIGN == '{name}'", conditions)
                self.assertIn(f"vars.{prefix}_QUALIFICATION_SHA != ''", conditions)
                self.assertIn(f"vars.{prefix}_QUALIFICATION_SHA == github.sha", conditions)
        intel = jobs["pkg_rc2_intel"]
        self.assertEqual(intel["runs-on"], "macos-15-intel")
        self.assertNotIn("strategy", intel)
        self.assertIn("github.run_attempt == '1'", intel["if"])
        self.assertIs(intel["steps"][0]["with"]["persist-credentials"], False)
        job = jobs["pkg"]
        for condition in ("github.run_attempt == '1'", "github.event_name == 'push'", str(apfs.REPOSITORY_ID)):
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
        script = "\n".join(step.get("run", "") for step in job["steps"])
        self.assertLess(script.index("test_installation_pkg.py"), script.index("installation_pkg.py qualify"))
        self.assertNotRegex(script, r"installation_(linux|macos)\.py|sudo |hdiutil |diskutil ")


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.mount = Path("/Volumes/Clisati-" + "a"*24)
        self.layout = pkg.Layout(Mock(mount=self.mount))
        self.product = inputs.Product(Path("test.pkg"), "1.0.1", inputs.SHA, "abc", ("./bin", "./bin/clisati"), ())
        self.receipt = {"pkgid": pkg.IDENTIFIER, "pkg-version": "1.0.1", "install-location": "usr/local",
                        "volume": str(self.mount), "install-time": 123}

    def test_receipt_identity_and_bom(self):
        validate = pkg.validate_receipt
        validate(self.receipt, self.product, self.product.bom, inputs.FILES, self.mount)
        for key in self.receipt:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(self.receipt | {key: 0}, self.product, self.product.bom, inputs.FILES, self.mount)
        for rows in ((), self.product.bom * 2, self.product.bom + ("./other",)):
            with self.assertRaises(ValueError):
                validate(self.receipt, self.product, rows, inputs.FILES, self.mount)
        for files in (inputs.FILES[1:], inputs.FILES + ("bin/other",), inputs.FILES * 2):
            with self.assertRaises(ValueError):
                validate(self.receipt, self.product, self.product.bom, files, self.mount)

    def test_only_known_empty_appledouble_entries_are_optional(self):
        row = "./bin/._clisati\t100755\t0\t0\t0\t0"
        product = inputs.Product(Path("test.pkg"), "1.0.1", inputs.SHA, "abc", self.product.bom + (row,), ())
        pkg.validate_receipt(self.receipt, product, self.product.bom, inputs.FILES, self.mount)
        pkg.validate_receipt(self.receipt, product, product.bom, inputs.FILES + ("bin/._clisati",), self.mount)
        with self.assertRaises(ValueError):
            pkg.validate_receipt(self.receipt, product, self.product.bom + (row + "1",), inputs.FILES, self.mount)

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
            campaign = Mock(layout=self.layout, packages={"1.0.1": self.product})
            with patch.object(pkg, "verify_install") as verify, patch.object(pkg, "absent") as absent, \
                    patch.object(pkg, "no_receipt") as no_receipt:
                if failure:
                    (verify if failure == "verify" else absent).side_effect = ValueError()
                    with self.assertRaises(ValueError):
                        pkg.Campaign.remove(campaign, self.product)
                    no_receipt.assert_not_called()
                else:
                    pkg.Campaign.remove(campaign, self.product)
                    no_receipt.assert_called_once_with(self.layout)
                calls = [] if failure == "verify" else [call("/bin/rm", path) for path in self.layout.files]
                if not failure:
                    calls.append(call(*self.layout.pkgutil, "--forget", pkg.IDENTIFIER))
                self.assertEqual(campaign.root.call_args_list, calls)

    def test_boot_receipt_and_wrong_location_rejected(self):
        for mount in ("/", "/Volumes/other", str(self.mount) + "/../other"):
            with self.assertRaises(ValueError):
                pkg.validate_receipt(self.receipt | {"volume": mount}, self.product,
                                     self.product.bom, inputs.FILES, self.mount)
        self.assertEqual(self.layout.bom, self.mount / "private/var/db/receipts/io.github.benabot.clisati.bom")
        self.assertEqual(self.layout.binary, self.mount / "usr/local/bin/clisati")

    def test_receipt_alias_is_exact_and_root_owned(self):
        for uid, link in ((0, "private/var"), (0, "/private/var"), (0, "../private/var"), (501, "private/var")):
            with patch.object(Path, "is_symlink", return_value=True), patch.object(os, "readlink", return_value=link), \
                    patch.object(Path, "lstat", return_value=Mock(st_uid=uid)):
                if not uid and link == "private/var":
                    self.layout.check_receipts()
                else:
                    with self.assertRaisesRegex(ValueError, "unexpected /var"):
                        self.layout.check_receipts()

    def test_installer_must_offer_the_exact_volume(self):
        mount = str(self.mount)
        for paths in (["/"], [mount + "-2"], [mount] * 2, [mount], ["/", mount + "/"]):
            replies = [self.reply([]), self.reply([{"MountPoint": name} for name in paths])]
            with patch.object(subprocess, "run", side_effect=replies) as tool:
                if paths in ([mount], ["/", mount + "/"]):
                    pkg.require_target(self.product, self.mount)
                else:
                    with self.assertRaisesRegex(ValueError, "stop APFS"):
                        pkg.require_target(self.product, self.mount)
                self.assertEqual([c.args[0] for c in tool.call_args_list],
                                 [[pkg.INSTALLER, flag, "-plist", "-pkg", self.product.path]
                                  for flag in ("-dominfo", "-volinfo")])

    @staticmethod
    def reply(value, code=0, stderr=b""):
        data = value if isinstance(value, bytes) else plistlib.dumps(value)
        return subprocess.CompletedProcess([], code, data, stderr)

    def test_installer_queries_precede_guard_and_receipt_setup(self):
        campaign = Mock(layout=self.layout, packages={"1.0.1": self.product})
        for domains, volumes in ((self.reply([], 1), self.reply([{"MountPoint": str(self.mount)}])),
                                 (self.reply([]), self.reply(b"unavailable", 1, b"cannot query")),
                                 (self.reply([]), self.reply([{"MountPoint": "/"}]))):
            with patch.object(subprocess, "run", side_effect=[domains, volumes]) as tool, \
                    patch.object(pkg, "guard") as guard, patch.object(pkg, "no_receipt") as receipt, \
                    self.assertRaisesRegex(ValueError, "stop APFS"):
                pkg.Campaign.qualify(campaign, self.product)
            self.assertEqual(tool.call_count, 2)
            guard.assert_not_called()
            receipt.assert_not_called()
            campaign.root.assert_not_called()

    def test_new_volume_needs_positive_empty_plist_evidence(self):
        for status in (0, 1):
            with self.subTest(status=status), patch.object(self.layout, "check_receipts"), \
                    patch.object(pkg, "absent") as absent, patch.object(Path, "iterdir", return_value=iter(())), \
                    patch.object(subprocess, "run", side_effect=[self.reply(b"", status), self.reply([])]) as tool:
                pkg.no_receipt(self.layout, initial=True)
                absent.assert_called_with(self.layout.plist, self.layout.bom)
                self.layout.volume.check.assert_called()
                self.assertEqual([c.args[0] for c in tool.call_args_list],
                                 [[*self.layout.pkgutil, flag] for flag in ("--pkgs", "--pkgs-plist")])
                self.assertTrue(all(c.kwargs["capture_output"] for c in tool.call_args_list))

    def test_receipt_failure_logs_separate_streams_and_exit(self):
        result = self.reply(b"partial output", 2, b"Permission denied")
        with patch.object(self.layout, "check_receipts"), patch.object(pkg, "absent"), \
                patch.object(subprocess, "run", return_value=result), redirect_stdout(io.StringIO()) as log, \
                self.assertRaises(ValueError):
            pkg.no_receipt(self.layout)
        for field in ("--pkgs-plist", "exit=2", "stdout=b'partial output'", "stderr=b'Permission denied'"):
            self.assertIn(field, log.getvalue())

    def test_receipt_errors_are_never_empty_inventories(self):
        empty = self.reply([])
        silent = self.reply(b"", 1)
        for plain, structured in ((self.reply(b"", 2), empty), (self.reply(b"", 1, b"Permission denied"), empty),
                                  (self.reply(b"unexpected", 1), empty), (silent, silent), (silent, self.reply([], 1)),
                                  (silent, self.reply([], 0, b"database corrupt")), (silent, self.reply(b"broken")),
                                  (silent, self.reply({})), (silent, self.reply([pkg.IDENTIFIER]))):
            with self.subTest(plain=plain, structured=structured), patch.object(self.layout, "check_receipts"), \
                    patch.object(pkg, "absent"), patch.object(Path, "iterdir", return_value=iter(())), \
                    patch.object(subprocess, "run", side_effect=[plain, structured]), self.assertRaises(ValueError):
                pkg.no_receipt(self.layout, initial=True)
        with patch.object(self.layout, "check_receipts"), patch.object(pkg, "absent"), \
                patch.object(Path, "iterdir", return_value=iter([self.layout.receipts / "unknown"])), \
                patch.object(subprocess, "run") as tool, self.assertRaises(ValueError):
            pkg.no_receipt(self.layout, initial=True)
        tool.assert_not_called()

    def test_later_absence_requires_success_without_initial_exception(self):
        with patch.object(self.layout, "check_receipts"), patch.object(pkg, "absent"), \
                patch.object(subprocess, "run", side_effect=[self.reply([], 1), self.reply([pkg.IDENTIFIER]),
                                                           self.reply([])]) as tool:
            for _ in range(2):
                with self.assertRaises(ValueError):
                    pkg.no_receipt(self.layout)
            pkg.no_receipt(self.layout)
            self.assertEqual([c.args[0] for c in tool.call_args_list], [[*self.layout.pkgutil, "--pkgs-plist"]] * 3)

    def test_only_authorized_commands(self):
        layout = self.layout
        args = (pkg.INSTALLER, "-dumplog", "-pkg", self.product.path, "-target", self.mount)
        products = {self.product.path: self.product.checksum}
        with patch.object(pkg, "digest", return_value=self.product.checksum), patch.object(layout, "check_receipts"):
            layout.check_command(args, products)
            layout.check_command((*layout.pkgutil, "--forget", pkg.IDENTIFIER), products)
            for forbidden in (args[:-1] + (Path("/"),), args[:-1] + (Path("/Volumes/other"),),
                              ("/usr/sbin/pkgutil", "--volume", "/", "--forget", pkg.IDENTIFIER),
                              ("/bin/rm", "-rf", self.mount), ("/bin/chmod", "0755", layout.binary),
                              ("/bin/rm", "/usr/local/bin/clisati"), ("/bin/bash", "-c", "exit")):
                with self.assertRaises(ValueError):
                    layout.check_command(forbidden, products)
            with self.assertRaises(ValueError):
                layout.check_command(args, {})

    def test_startup_occupation_blocks_operation(self):
        with patch.object(pkg, "absent", side_effect=ValueError("occupied")), self.assertRaises(ValueError):
            pkg.boot_unchanged()
        with patch.object(pkg, "absent"), patch.object(subprocess, "check_output", return_value=pkg.IDENTIFIER), \
                self.assertRaises(ValueError):
            pkg.boot_unchanged()

    def test_distribution_domains(self):
        root = ET.fromstring('<installer-gui-script><options hostArchitectures="arm64,x86_64"/></installer-gui-script>')
        inputs.check_distribution(root)
        domains = ET.SubElement(root, "domains", enable_anywhere="true")
        inputs.check_distribution(root)
        for value in ("false", "script()", ""):
            domains.set("enable_anywhere", value)
            with self.assertRaises(ValueError):
                inputs.check_distribution(root)
        root.remove(domains)
        root.find("options").set("rootVolumeOnly", "true")
        with self.assertRaises(ValueError):
            inputs.check_distribution(root)

    def test_refusal_cannot_change_a_protected_path(self):
        campaign = Mock(layout=self.layout)
        with patch.object(pkg, "state", side_effect=[1]*6 + [1]*5 + [2]), self.assertRaisesRegex(ValueError, "changed"):
            pkg.Campaign.reject(campaign, self.product, "expected refusal")

    def test_source_mismatch_stops_before_packaging(self):
        with patch.object(inputs.reference, "check_checkout", side_effect=ValueError("unexpected source")), \
                patch.object(subprocess, "run") as tool, self.assertRaisesRegex(ValueError, "unexpected source"):
            inputs.recipes(Path("unused"), Path("unused"))
        tool.assert_not_called()


class VolumeTests(unittest.TestCase):
    def setUp(self):
        self.mount = Path("/Volumes/Clisati-" + "b"*24)
        self.info = {"MountPoint": str(self.mount), "VolumeName": self.mount.name, "FilesystemType": "apfs",
                     "GlobalPermissionsEnabled": True, "Writable": True, "WritableVolume": True,
                     "APFSContainerReference": "disk8", "DeviceIdentifier": "disk8s1",
                     "DeviceNode": "/dev/disk8s1", "VolumeUUID": str(uuid.uuid4()).upper()}
        self.container = {"ContainerReference": "disk8", "PhysicalStores": [{"DeviceIdentifier": "disk7s1"}],
                          "Volumes": [{"DeviceIdentifier": "disk8s1", "APFSVolumeUUID": self.info["VolumeUUID"]}]}
        # Reduced hdiutil plist. The store, synthesized container and mounted volume are distinct.
        self.entities = [
            {"content-hint": "GUID_partition_scheme", "dev-entry": "/dev/disk7"},
            {"content-hint": "7C3457EF-0000-11AA-AA11-00306543ECAC", "dev-entry": "/dev/disk7s1"},
            {"content-hint": "EF57347C-0000-11AA-AA11-00306543ECAC", "dev-entry": "/dev/disk8"},
            {"content-hint": "41504653-0000-11AA-AA11-00306543ECAC", "dev-entry": "/dev/disk8s1",
             "mount-point": str(self.mount)},
        ]

    def test_create_blank_image_in_private_workspace(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs.os, "getenv", return_value=None), \
                patch.object(apfs, "runner", return_value=(Path(work), "darwin_arm64")) as runner, \
                patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "create")) as tool:
            with self.assertRaises(subprocess.CalledProcessError), apfs.isolated_volume(Mock()):
                self.fail("unexpected attachment")
            runner.assert_called_once_with()
            tool.assert_called_once()
            args = tool.call_args.args[0]
            image = args[-1]
            self.assertEqual(image.parent, Path(work).resolve())
            self.assertRegex(image.name, r"^Clisati-[0-9a-f]{24}\.dmg$")
            self.assertEqual(args, [apfs.HDI, "create", "-size", "512m", "-layout", "GPTSPUD", "-fs", "APFS",
                                    "-volname", image.stem, "-uid", "0", "-gid", "0", "-mode", "0755",
                                    "-type", "UDIF", image])

    def test_attachment_metadata_and_cleanup_reject_existing_backing_disk(self):
        with tempfile.TemporaryDirectory() as work, patch.object(subprocess, "check_output") as output, \
                patch.object(subprocess, "run") as tool:
            image = Path(work) / f"{self.mount.name}.dmg"
            image.touch()
            output.side_effect = [
                plistlib.dumps(self.info), plistlib.dumps({"Containers": [self.container]}),
                plistlib.dumps({"images": [{"image-path": str(image), "system-entities": self.entities}]}),
            ]
            self.assertEqual(apfs.identity(self.mount, "/dev/disk7", ()),
                             ("disk8s1", uuid.UUID(self.info["VolumeUUID"])))
            with self.assertRaisesRegex(ValueError, "pre-existing"):
                apfs.cleanup(image, image.lstat(), {"/dev/disk7"}, None)
            self.assertEqual([c.args[0] for c in output.call_args_list], [
                (apfs.DISK, "info", "-plist", self.mount), (apfs.DISK, "apfs", "list", "-plist"),
                (apfs.HDI, "info", "-plist")])
            self.assertTrue(image.exists())
            tool.assert_not_called()

    def test_ownership_filesystem_and_device_identity(self):
        def validate(info, container, existing=()):
            return apfs.validate_apfs(info, [container], self.mount, "/dev/disk7", existing)
        self.assertEqual(validate(self.info, self.container)[0], "disk8s1")
        for key, wrong in (("MountPoint", "/"), ("FilesystemType", "hfs"), ("GlobalPermissionsEnabled", False),
                           ("Writable", False), ("WritableVolume", False), ("DeviceNode", "/dev/disk1"),
                           ("APFSContainerReference", "disk6"), ("VolumeName", "other"),
                           ("VolumeUUID", str(uuid.uuid4()))):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(self.info | {key: wrong}, self.container)
        for change in ({"PhysicalStores": [{"DeviceIdentifier": "disk71s2"}]},
                       {"Volumes": self.container["Volumes"] * 2}, {"ContainerReference": "disk1"}):
            with self.assertRaises(ValueError):
                validate(self.info, self.container | change)
        for dev in ("/dev/disk8", "/dev/disk8s1"):
            with self.assertRaises(ValueError):
                validate(self.info, self.container, [dev])
        with self.assertRaises(ValueError):
            apfs.backing(self.entities, ["/dev/disk7"])

    def test_initialization_changes_only_missing_root_metadata_on_the_verified_mount(self):
        work = Path.cwd()
        volume = Mock(mount=self.mount, image=work / f"{self.mount.name}.dmg")
        for uid, gid, mode, commands in (
                (0, 0, 0o755, []),
                (501, 20, 0o755, [("/usr/sbin/chown", "0:0")]),
                (0, 0, 0o775, [("/bin/chmod", "0755")]),
                (501, 20, 0o700, [("/usr/sbin/chown", "0:0"), ("/bin/chmod", "0755")])):
            item = Mock(st_dev=123, st_ino=2, st_uid=uid, st_gid=gid, st_mode=stat.S_IFDIR | mode)
            volume.verified_root = Mock(return_value=item)
            with self.subTest(uid=uid, mode=mode), patch.object(apfs, "runner", return_value=(work, "test")), \
                    patch.object(os, "getenv", return_value=None), patch.object(os, "getuid", return_value=501), \
                    patch.object(os, "open", return_value=42), patch.object(os, "close") as close, \
                    patch.object(os, "fstat", return_value=item), patch.object(Path, "lstat",
                        return_value=Mock(st_uid=0, st_mode=stat.S_IFDIR | 0o755)), \
                    patch.object(subprocess, "check_output", return_value=b"drwxr-xr-x  1 0 0 ...\n"), \
                    patch.object(subprocess, "run") as tool:
                check_startup = Mock()
                apfs.initialize_root(volume, check_startup)
                self.assertEqual(check_startup.call_count, len(commands))
                self.assertEqual(volume.verified_root.call_count, 1 + len(commands))
                self.assertEqual([c.args[0] for c in tool.call_args_list],
                                 [["/usr/bin/sudo", "-n", *cmd, self.mount] for cmd in commands])
                self.assertEqual(close.call_count, bool(commands))
                if commands:
                    with self.assertRaisesRegex(ValueError, "root:wheel"):
                        apfs.Volume.check(volume)  # A tool exit code alone is insufficient.
                    check_startup.reset_mock()
                    tool.side_effect = subprocess.CalledProcessError(1, commands[0][0])
                    with self.assertRaises(subprocess.CalledProcessError):
                        apfs.initialize_root(volume, check_startup)
                    check_startup.assert_called_once_with()
                    self.assertEqual(close.call_count, 2)

    def test_initialization_refuses_unauthorized_or_changed_mount_and_acl(self):
        work = Path.cwd()
        volume = Mock(mount=self.mount, image=work / f"{self.mount.name}.dmg")
        item = Mock(st_dev=123, st_ino=2, st_uid=0, st_gid=0, st_mode=stat.S_IFDIR | 0o775)
        volume.verified_root.return_value = item
        with patch.object(subprocess, "run") as tool, patch.object(os, "getenv", return_value=None), \
                patch.object(os, "open", return_value=42) as opened, patch.object(os, "close"), \
                patch.object(os, "fstat", return_value=Mock(st_dev=124, st_ino=2)), \
                patch.object(Path, "lstat", return_value=Mock(st_uid=0, st_mode=stat.S_IFDIR | 0o755)), \
                patch.object(subprocess, "check_output") as listing:
            with self.assertRaisesRegex(ValueError, "disposable"):
                apfs.initialize_root(volume, Mock())
            with patch.object(apfs, "runner", return_value=(work.parent, "test")), \
                    self.assertRaisesRegex(ValueError, "initialization context"):
                apfs.initialize_root(volume, Mock())
            opened.assert_not_called()
            with patch.object(apfs, "runner", return_value=(work, "test")):
                listing.return_value = b"drwxr-xr-x@ 1 0 0 ...\n 0: everyone allow add_file\n"
                with self.assertRaisesRegex(ValueError, "ACL"):
                    apfs.initialize_root(volume, Mock())
                listing.return_value = b"drwxr-xr-x  1 0 0 ...\n"
                with self.assertRaisesRegex(ValueError, "mount changed"):
                    apfs.initialize_root(volume, Mock())
            tool.assert_not_called()

    def test_no_escape_or_foreign_device(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work).resolve()
            device = root.stat().st_dev
            (root / "inside").mkdir()
            (root / "redirect").symlink_to(root.parent)
            apfs.check_path(root, device, root / "inside/new", missing=True)
            for path in (root, root.parent / "other", root / "../other", root / "redirect/out",
                         root / "redirect", Path("relative")):
                with self.subTest(path=path), self.assertRaises(ValueError):
                    apfs.check_path(root, device, path, missing=True)
            with self.assertRaises(ValueError):
                apfs.check_path(root, device + 1, root / "inside")

    def test_cleanup_retries_only_the_image_disk(self):
        busy = Mock(returncode=1, stderr="hdiutil: couldn't eject disk7 - Resource busy\n")
        localized = Mock(returncode=errno.EBUSY, stderr="hdiutil: Ressource occupée\n")
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached",
                side_effect=[self.entities] * 4 + [None, None]), patch.object(apfs.time, "sleep") as sleep, \
                patch.object(subprocess, "run", side_effect=[busy, localized, busy, Mock(returncode=0)]) as tool:
            image = Path(work) / "fixture"
            image.touch()
            apfs.cleanup(image, image.lstat(), (), "/dev/disk7")
            self.assertFalse(image.exists())
            self.assertEqual(sleep.call_args_list, [call(1), call(2), call(4)])
            self.assertEqual([item.args[0] for item in tool.call_args_list], [[apfs.HDI, "detach", "/dev/disk7"]] * 4)

    def test_cleanup_waits_for_detach_and_mount_disappearance_without_resending(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached",
                side_effect=[self.entities, self.entities, None, None, None]), \
                patch.object(os.path, "lexists", side_effect=[True, False, False]), \
                patch.object(apfs.time, "sleep") as sleep, \
                patch.object(subprocess, "run", return_value=Mock(returncode=0)) as tool:
            image = Path(work) / self.mount.name
            image.touch()
            apfs.cleanup(image, image.lstat(), (), "/dev/disk7")
            self.assertFalse(image.exists())
            self.assertEqual(sleep.call_args_list, [call(1), call(2)])
            self.assertEqual(tool.call_args.args[0], [apfs.HDI, "detach", "/dev/disk7"])
            tool.assert_called_once()

    def test_cleanup_preserves_image_when_mount_disappearance_is_uncertain(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached", return_value=None), \
                patch.object(os.path, "lexists", return_value=True), patch.object(apfs.time, "sleep"), \
                patch.object(subprocess, "run") as tool:
            image = Path(work) / self.mount.name
            image.touch()
            with self.assertRaisesRegex(ValueError, "mount point survived detach"):
                apfs.cleanup(image, image.lstat(), (), "/dev/disk7")
            self.assertTrue(image.exists())
            tool.assert_not_called()

    def test_cleanup_rejects_replaced_backing_disk_during_retry_after_partial_attach(self):
        changed = [self.entities[0] | {"dev-entry": "/dev/disk9"}, *self.entities[1:]]
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached",
                side_effect=[self.entities, changed]), patch.object(apfs.time, "sleep"), \
                patch.object(subprocess, "run", return_value=Mock(returncode=errno.EBUSY, stderr="")) as tool:
            image = Path(work) / "fixture"
            image.touch()
            with self.assertRaisesRegex(ValueError, "refusing to detach a different disk"):
                apfs.cleanup(image, image.lstat(), (), None)
            self.assertTrue(image.exists())
            tool.assert_called_once()

    def test_cleanup_stops_on_a_permanent_detach_error(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached", return_value=self.entities), \
                patch.object(apfs.time, "sleep") as sleep, patch.object(subprocess, "run",
                return_value=Mock(returncode=1, stderr="unexpected detach failure")) as tool:
            image = Path(work) / "fixture"
            image.touch()
            with self.assertRaisesRegex(ValueError, "unexpected detach failure"):
                apfs.cleanup(image, image.lstat(), (), "/dev/disk7")
            self.assertTrue(image.exists())
            tool.assert_called_once()
            sleep.assert_not_called()

    def test_cleanup_refuses_wrong_disk_or_replaced_image(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached", return_value=self.entities), \
                patch.object(subprocess, "run") as tool:
            image = Path(work) / "fixture"
            image.touch()
            original = image.lstat()
            with self.assertRaises(ValueError):
                apfs.cleanup(image, original, (), "/dev/disk6")
            image.rename(image.with_suffix(".original"))
            image.touch()
            with self.assertRaises(ValueError):
                apfs.cleanup(image, original, (), "/dev/disk7")
            self.assertTrue(image.exists())
            tool.assert_not_called()

    def test_cleanup_after_installer_failure(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "runner", return_value=(Path(work), "test")), \
                patch.dict(os.environ, {}, clear=True), patch.object(apfs, "plist") as plist, \
                patch.object(apfs, "attached", side_effect=[self.entities, None, None]), patch.object(subprocess, "run") as tool, \
                patch.object(apfs, "identity", return_value=("disk8s1", uuid.uuid4())), \
                patch.object(apfs.Volume, "verified_root", return_value=Mock(st_uid=0, st_gid=0, st_mode=0o755)), \
                patch.object(Path, "lstat", autospec=True, side_effect=Path.lstat) as lstat:
            original = lstat.side_effect

            def fake_stat(path):
                if path.parent == Path("/Volumes"):
                    return Mock(st_dev=123)
                return original(path)

            def command(args, **kwargs):
                if args[1] == "create":
                    image = args[-1]
                    self.assertEqual(image.parent, Path(work).resolve())
                    image.touch()
                    plist.return_value = {"system-entities": self.entities[:-1] + [
                        self.entities[-1] | {"mount-point": "/Volumes/" + image.stem}]}
                return Mock(returncode=0)
            lstat.side_effect = fake_stat
            tool.side_effect = command
            with patch.object(Path, "glob", return_value=[]), self.assertRaisesRegex(RuntimeError, "Installer failed"), \
                    apfs.isolated_volume(Mock()) as volume:
                self.assertEqual(volume.device, "disk8s1")
                plist.assert_called_once_with(apfs.HDI, "attach", "-plist", "-owners", "on", "-noautoopen", volume.image)
                raise RuntimeError("Installer failed")
            self.assertEqual(tool.call_args.args[0], [apfs.HDI, "detach", "/dev/disk7"])
            self.assertFalse(list(Path(work).iterdir()))

    def test_persistently_busy_image_is_preserved(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "attached", return_value=self.entities), \
                patch.object(apfs.time, "sleep") as sleep, patch.object(subprocess, "run",
                return_value=Mock(returncode=errno.EBUSY, stderr="Resource busy")) as tool:
            image = Path(work) / "fixture"
            image.touch()
            with self.assertRaisesRegex(ValueError, "still attached"):
                apfs.cleanup(image, image.lstat(), (), "/dev/disk7")
            self.assertEqual(sleep.call_args_list, [call(delay) for delay in (1, 2, 4, 8, 15, 30)])
            self.assertEqual(tool.call_count, 7)
            self.assertTrue(all(item.args[0] == [apfs.HDI, "detach", "/dev/disk7"] for item in tool.call_args_list))
            self.assertTrue(image.exists())

    def test_partial_attachment_is_cleaned_after_error(self):
        with tempfile.TemporaryDirectory() as work, patch.object(apfs, "runner", return_value=(Path(work), "test")), \
                patch.dict(os.environ, {}, clear=True), patch.object(apfs, "plist", side_effect=ValueError("attach")), \
                patch.object(apfs, "attached", side_effect=[self.entities, None, None]), patch.object(subprocess, "run") as tool:
            def command(args, **kwargs):
                if args[1] == "create":
                    args[-1].touch()
                return Mock(returncode=0)
            tool.side_effect = command
            with patch.object(Path, "glob", return_value=[]), self.assertRaisesRegex(ValueError, "attach"), \
                    apfs.isolated_volume(Mock()):
                self.fail("unexpected attachment")
            self.assertEqual(tool.call_args.args[0], [apfs.HDI, "detach", "/dev/disk7"])
            self.assertFalse(list(Path(work).iterdir()))


if __name__ == "__main__":
    unittest.main()
