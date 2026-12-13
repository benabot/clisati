"""Exercise refusal paths for the pinned installation reference."""

import copy
import unittest

import installation_reference as reference


class InstallationReferenceTests(unittest.TestCase):
    def setUp(self):
        repository = {"id": reference.REPOSITORY_ID, "full_name": reference.REPOSITORY}
        self.run = {
            "id": reference.RUN, "path": reference.WORKFLOW, "event": "push", "status": "completed",
            "conclusion": "success", "head_sha": reference.SOURCE_SHA, "head_branch": "dev",
            "run_attempt": reference.ATTEMPT, "repository": repository, "head_repository": dict(repository),
        }
        self.artifact = {
            "expired": False, "id": reference.ARTIFACT, "name": f"clisati-snapshot-{reference.ATTEMPT}",
            "digest": f"sha256:{reference.ZIP_DIGEST}",
            "workflow_run": {
                "id": reference.RUN, "repository_id": reference.REPOSITORY_ID,
                "head_repository_id": reference.REPOSITORY_ID, "head_sha": reference.SOURCE_SHA, "head_branch": "dev",
            },
        }
        self.digest = "a" * 64
        self.result = {
            "signature": {"certificate": {
                "runInvocationURI": reference.INVOCATION, "sourceRepositoryIdentifier": str(reference.REPOSITORY_ID),
                "buildTrigger": "push",
            }},
            "statement": {"subject": [{"name": reference.ARCHIVE, "digest": {"sha256": self.digest}}],
                          "predicate": {"runDetails": {"metadata": {"invocationId": reference.INVOCATION}}}},
        }

    def test_exact_run_and_artifact(self):
        reference.check_run(self.run, self.artifact)

    def test_refuses_wrong_workflow_repository_sha_attempt_or_run(self):
        for key, value in {
            "path": ".github/workflows/ci.yml", "head_repository": {"id": 0, "full_name": "fork/clisati"},
            "head_sha": "b" * 40, "run_attempt": 2, "id": reference.RUN + 1,
        }.items():
            with self.subTest(key=key), self.assertRaises(ValueError):
                reference.check_run(self.run | {key: value}, self.artifact)

    def test_refuses_expiration_wrong_artifact_or_zip_digest(self):
        for key, value in {"expired": True, "id": 0, "digest": "sha256:" + "b" * 64}.items():
            with self.subTest(key=key), self.assertRaises(ValueError):
                reference.check_run(self.run, self.artifact | {key: value})
        with self.assertRaisesRegex(ValueError, "Artifact source"):
            reference.check_run(self.run, self.artifact | {"workflow_run": self.artifact["workflow_run"] | {"id": 0}})

    def test_accepts_signed_invocation_and_exact_subject(self):
        reference.check_attestation([{"verificationResult": self.result}], self.digest)

    def test_refuses_another_signed_run_despite_expected_predicate(self):
        result = copy.deepcopy(self.result)
        result["signature"]["certificate"]["runInvocationURI"] = reference.INVOCATION[:-1] + "2"
        with self.assertRaisesRegex(ValueError, "signed invocation"):
            reference.check_attestation([{"verificationResult": result}], self.digest)

    def test_refuses_a_wrong_or_ambiguous_subject(self):
        subjects = self.result["statement"]["subject"]
        for bad_subjects in (
            [{"name": "other.tar.gz", "digest": {"sha256": self.digest}}],
            [{"name": reference.ARCHIVE, "digest": {"sha256": "b" * 64}}],
            subjects * 2,
        ):
            result = self.result | {"statement": {"subject": bad_subjects}}
            with self.subTest(subjects=bad_subjects), self.assertRaisesRegex(ValueError, "exact signed invocation and subject"):
                reference.check_attestation([{"verificationResult": result}], self.digest)


if __name__ == "__main__":
    unittest.main()
