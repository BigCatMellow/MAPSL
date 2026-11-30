"""H4 / E4 / 6.5: validation at the submit and review-start boundaries.

The end-to-end cases drive a disposable Git checkout through the supported
CLI path (`flow start` -> edit -> `submit` -> `flow review-start` ->
`flow review-record`) with one run-bound EnvironmentSpec.
"""

from __future__ import annotations

from contextlib import closing, redirect_stdout
import io
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from runtime.cli import main
from runtime.environment import (
    CommandOutcome,
    changed_artifacts,
    check_artifact_syntax,
    deadline_executor,
)
from runtime.flow_validation import flow_submit
from runtime.state import TaskStore

PY = sys.executable
GIT_ENV = {
    **os.environ,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}


def git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, env=GIT_ENV, timeout=30
    )


def spec(*, quick: list[str], normal: list[str] | None = None) -> dict:
    return {
        "environment_id": "fixture-env",
        "version": 1,
        "repository": {"base_revision": None, "require_clean_worktree": False},
        "runtimes": {"python": "3"},
        "required_tools": ["git"],
        "setup": {"commands": []},
        "validation": {
            "quick": quick,
            "normal": normal if normal is not None else quick,
            "full": quick,
        },
        "network": {"mode": "NOT_REQUIRED", "allowed_domains": []},
        "secrets": {"required_names": []},
        "artifacts": {"dependency_inputs": []},
    }


def contract(*, environment: bool = True) -> dict:
    value = {
        "title": "Validation boundary fixture",
        "outcome": "Edits are validated at submit and review",
        "task_type": "IMPLEMENTATION",
        "owner": "author",
        "risk": "LOW",
        "decision_authority": "bounded implementation",
        "verification": "boundary validation tests",
        "evidence_expected": "validation records",
        "review_required": "INDEPENDENT_REVIEW",
        "escalation": "operator on scope change",
        "inputs": ["README.md"],
        "sources": ["AGENTS.md"],
        "dependencies": [],
        "output_paths": ["src", "data"],
        "non_goals": ["no provider launch"],
        "acceptance_criteria": ["invalid edits are reported before review"],
        "stop_conditions": ["stop on scope change"],
        "policy": {
            "requires_operator_approval": False,
            "destructive_action": False,
            "external_side_effect": False,
            "security_sensitive": False,
            "broad_architecture": False,
            "paid_execution": False,
        },
    }
    if environment:
        value["environment"] = {"spec_ref": "env/spec.json", "max_age_seconds": 3600}
    return value


class ArtifactSyntaxTests(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.addCleanup(self.td.cleanup)
        self.root = Path(self.td.name)

    def test_python_and_json_are_parsed_and_failures_name_the_artifact(self):
        (self.root / "ok.py").write_text("x = 1\n")
        (self.root / "bad.py").write_text("def broken(:\n")
        (self.root / "ok.json").write_text('{"a": 1}')
        (self.root / "bad.json").write_text('{"a": }')
        (self.root / "notes.txt").write_text("free text {")
        result = check_artifact_syntax(
            self.root, ["ok.py", "bad.py", "ok.json", "bad.json", "notes.txt", "gone.py"]
        )
        states = {check.path: check.state for check in result.checks}
        self.assertTrue(result.complete)
        self.assertFalse(result.passed)
        self.assertEqual(
            states,
            {
                "ok.py": "PASSED",
                "bad.py": "FAILED",
                "ok.json": "PASSED",
                "bad.json": "FAILED",
                "notes.txt": "NOT_CHECKED",
                "gone.py": "DELETED",
            },
        )

    def test_unknown_or_escaping_artifacts_never_pass(self):
        self.assertFalse(check_artifact_syntax(self.root, None).complete)
        escaped = check_artifact_syntax(self.root, ["../outside.py"])
        self.assertFalse(escaped.passed)
        outside = Path(tempfile.mkdtemp())
        self.addCleanup(lambda: __import__("shutil").rmtree(outside))
        (outside / "x.py").write_text("x = 1\n")
        (self.root / "link.py").symlink_to(outside / "x.py")
        self.assertFalse(check_artifact_syntax(self.root, ["link.py"]).passed)

    def test_changed_artifacts_from_git(self):
        repo = self.root / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        (repo / "a.py").write_text("a = 1\n")
        self.assertEqual(changed_artifacts(repo), ("git:no_commits", ("a.py",)))
        git(repo, "add", "a.py")
        git(repo, "commit", "-q", "-m", "base")
        self.assertEqual(changed_artifacts(repo), ("git:HEAD", ()))
        (repo / "a.py").write_text("a = 2\n")
        (repo / "b.json").write_text("{}")
        self.assertEqual(changed_artifacts(repo), ("git:HEAD", ("a.py", "b.json")))
        self.assertIsNone(changed_artifacts(repo, base_revision="no-such-rev")[1])
        self.assertIsNone(changed_artifacts(repo, base_revision="--output=x")[1])
        plain = self.root / "plain"
        plain.mkdir()
        self.assertEqual(changed_artifacts(plain), ("git_unavailable", None))

    def test_subdirectory_root_paths_are_root_relative(self):
        repo = self.root / "repo"
        (repo / "sub").mkdir(parents=True)
        (repo / "top.py").write_text("x = 1\n")
        (repo / "sub" / "a.py").write_text("a = 1\n")
        git(repo, "init", "-q")
        git(repo, "add", ".")
        git(repo, "commit", "-q", "-m", "base")
        (repo / "sub" / "a.py").write_text("def broken(:\n")
        (repo / "top.py").write_text("x = 2\n")
        self.assertEqual(changed_artifacts(repo / "sub"), ("git:HEAD", ("a.py",)))
        result = check_artifact_syntax(repo / "sub", ["a.py"])
        self.assertEqual([c.state for c in result.checks], ["FAILED"])

    def test_pathologically_nested_json_fails_instead_of_raising(self):
        (self.root / "deep.json").write_text("[" * 200000 + "]" * 200000)
        result = check_artifact_syntax(self.root, ["deep.json"])
        self.assertFalse(result.passed)
        self.assertIn("too complex", result.checks[0].detail)

    def test_declared_missing_artifact_fails_and_checks_record_hashes(self):
        (self.root / "ok.json").write_text("{}")
        result = check_artifact_syntax(
            self.root, ["ok.json", "missing.py"], must_exist=["missing.py"]
        )
        self.assertEqual([c.state for c in result.checks], ["PASSED", "FAILED"])
        self.assertEqual(len(result.checks[0].sha256 or ""), 64)

    def test_deadline_executor_bounds_the_tier_wall_clock(self):
        hung = deadline_executor(0.5)(f"{PY} -c 'import time; time.sleep(5)'", self.root)
        self.assertIsNone(hung.returncode)
        self.assertFalse(hung.passed)
        exhausted = deadline_executor(0)("true", self.root)
        self.assertIsNone(exhausted.returncode)
        self.assertFalse(exhausted.passed)


class BoundaryWorkflowTests(unittest.TestCase):
    """Disposable checkout through the supported CLI path."""

    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.addCleanup(self.td.cleanup)
        self.root = Path(self.td.name)
        self.repo = self.root / "repo"
        self.db = str(self.root / "maps.db")
        for name in ("src", "data", "env"):
            (self.repo / name).mkdir(parents=True)
        (self.repo / "README.md").write_text("fixture\n")
        (self.repo / "AGENTS.md").write_text("authority\n")
        (self.repo / "src" / "app.py").write_text("VALUE = 1\n")
        (self.repo / "data" / "config.json").write_text('{"value": 1}\n')
        self.write_spec(quick=[f"{PY} -m compileall -q src"])
        git(self.repo, "init", "-q")
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-q", "-m", "base")

    def write_spec(self, **kwargs) -> None:
        (self.repo / "env" / "spec.json").write_text(json.dumps(spec(**kwargs)))

    def cli(self, *args: str) -> tuple[int, dict]:
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(["--db", self.db, *args])
        return code, json.loads(out.getvalue())

    def started(self, *, environment: bool = True) -> tuple[str, str]:
        code, created = self.cli("create", "--title", "boundary fixture")
        self.assertEqual(code, 0, created)
        task_id = created["task"]["task_id"]
        contract_path = self.root / f"{task_id}.json"
        contract_path.write_text(json.dumps(contract(environment=environment)))
        self.assertEqual(self.cli("shape", task_id, "--contract-json", str(contract_path))[0], 0)
        self.assertEqual(self.cli("promote", task_id, "--actor", "operator")[0], 0)
        code, started = self.cli(
            "flow", "start", task_id, "--worker-id", "author", "--repo-root", str(self.repo)
        )
        self.assertEqual(code, 0, started)
        return task_id, started["run_manifest"]["run_id"]

    def submit(self, task_id: str, run_id: str, *extra: str) -> tuple[int, dict]:
        return self.cli(
            "submit", task_id, "author", "--evidence", "edit done", "--run-id", run_id,
            "--validate-repo-root", str(self.repo), *extra,
        )

    def store(self) -> TaskStore:
        return TaskStore(self.db)

    def test_invalid_python_then_json_refused_valid_edit_proceeds_to_accepted(self):
        task_id, run_id = self.started()
        store = self.store()
        spec_hash = store.list_run_environment_evidence(run_id)[0]["environment_spec_hash"]

        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 2)
        self.assertEqual(result["failed_step"], "mutation_validation")
        self.assertEqual(result["step_result"]["code"], "VALIDATION_BLOCKED_SUBMISSION")
        self.assertEqual(result["validation"]["status"], "FAILED")
        self.assertFalse(result["validation"]["passed"])
        self.assertEqual(store.get_task(task_id)["status"], "ACTIVE")

        # JSON is not covered by the fixture's quick tier (compileall); the
        # affected-artifact check still names it.
        (self.repo / "src" / "app.py").write_text("VALUE = 2\n")
        (self.repo / "data" / "config.json").write_text('{"value": }\n')
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 2)
        checks = result["validation"]["record"]["result_snapshot"]["artifact_syntax"]["checks"]
        self.assertIn({"path": "data/config.json", "state": "FAILED"},
                      [{k: c[k] for k in ("path", "state")} for c in checks])

        (self.repo / "data" / "config.json").write_text('{"value": 2}\n')
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 0, result)
        self.assertEqual(result["code"], "FLOW_SUBMITTED")
        self.assertEqual(result["validation"]["status"], "PASSED")
        self.assertEqual(store.get_task(task_id)["status"], "READY_FOR_REVIEW")

        code, review = self.cli(
            "flow", "review-start", task_id, "--reviewer-id", "reviewer", "--run-id", run_id,
            "--validate-repo-root", str(self.repo), "--enforce-validation",
        )
        self.assertEqual(code, 0, review)
        self.assertEqual(review["validation"]["tier"], "normal")
        self.assertEqual(review["validation"]["status"], "PASSED")

        # Before acceptance: every result is on the same run, with tier,
        # artifacts and the one run-bound spec hash.
        records = store.trace_task(task_id)["runs"][0]["validation_results"]
        self.assertEqual(
            [(r["boundary"], r["tier"], r["status"], r["enforced"]) for r in records],
            [
                ("MUTATION", "quick", "FAILED", True),
                ("MUTATION", "quick", "FAILED", True),
                ("MUTATION", "quick", "PASSED", True),
                ("REVIEW", "normal", "PASSED", True),
            ],
        )
        self.assertEqual({r["run_id"] for r in records}, {run_id})
        # A syntax failure stops before the tier, so no spec is claimed for it.
        self.assertEqual(
            [r["environment_spec_hash"] for r in records], [None, None, spec_hash, spec_hash]
        )
        self.assertEqual(
            records[0]["result_snapshot"]["tier"],
            {"attempted": False, "reason": "artifact_syntax_failed"},
        )
        self.assertEqual(records[0]["artifacts"], ["src/app.py"])
        self.assertEqual(records[0]["artifact_source"], "git:HEAD")

        code, recorded = self.cli(
            "flow", "review-record", task_id, "--reviewer-id", "reviewer",
            "--verdict", "APPROVED", "--summary", "validated",
        )
        self.assertEqual(code, 0, recorded)
        self.assertEqual(recorded["new_status"], "DONE")

    def test_advisory_failure_is_reported_and_never_reads_as_passed(self):
        task_id, run_id = self.started()
        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.submit(task_id, run_id)
        self.assertEqual(code, 0, result)
        self.assertEqual(result["code"], "FLOW_SUBMITTED")
        self.assertEqual(result["validation"]["status"], "FAILED")
        self.assertFalse(result["validation"]["passed"])
        self.assertFalse(result["validation"]["enforced"])
        events = [e["event_type"] for e in self.store().list_events(task_id)]
        self.assertLess(events.index("RUN_VALIDATION_RECORDED"), events.index("TASK_SUBMITTED"))

    def test_failing_tier_command_blocks_and_preserves_output(self):
        self.write_spec(quick=[f"{PY} -c \"import sys; print('tier says no'); sys.exit(3)\""])
        git(self.repo, "commit", "-q", "-am", "failing spec")
        task_id, run_id = self.started()
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 2)
        tier = result["validation"]["record"]["result_snapshot"]["tier"]
        self.assertEqual(tier["result"]["ran"][0]["returncode"], 3)
        self.assertIn("tier says no", tier["result"]["ran"][0]["output"])

    def test_no_run_bound_spec_is_incomplete_and_blocks_when_enforced(self):
        task_id, run_id = self.started(environment=False)
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 2)
        self.assertEqual(result["validation"]["status"], "INCOMPLETE")
        snapshot = result["validation"]["record"]["result_snapshot"]
        self.assertEqual(snapshot["tier"], {"attempted": False, "reason": "no_spec_bound"})
        self.assertIsNone(result["validation"]["record"]["environment_spec_hash"])

    def test_timeout_is_incomplete_not_passed(self):
        self.write_spec(quick=[f"{PY} -c 'import time; time.sleep(5)'"])
        git(self.repo, "commit", "-q", "-am", "slow spec")
        task_id, run_id = self.started()
        result = flow_submit(
            self.store(), task_id, "author", "done", run_id=run_id,
            repo_root=self.repo, enforce=True, budget_seconds=0.5,
        )
        self.assertFalse(result["ok"])
        self.assertEqual(result["validation"]["status"], "INCOMPLETE")

    def test_enforced_review_failure_refuses_before_claim(self):
        task_id, run_id = self.started()
        self.assertEqual(self.submit(task_id, run_id, "--enforce-validation")[0], 0)
        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.cli(
            "flow", "review-start", task_id, "--reviewer-id", "reviewer", "--run-id", run_id,
            "--validate-repo-root", str(self.repo), "--validation-tier", "full",
            "--enforce-validation",
        )
        self.assertEqual(code, 2)
        self.assertEqual(result["step_result"]["code"], "VALIDATION_BLOCKED_REVIEW")
        self.assertEqual(result["validation"]["tier"], "full")
        self.assertEqual(self.store().list_reviews(task_id), [])
        self.assertEqual(self.store().get_task(task_id)["status"], "READY_FOR_REVIEW")

    def test_default_submit_and_review_paths_are_unchanged(self):
        task_id, run_id = self.started()
        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.cli(
            "submit", task_id, "author", "--evidence", "done", "--run-id", run_id
        )
        self.assertEqual((code, result["code"]), (0, "SUBMITTED"))
        code, review = self.cli("flow", "review-start", task_id, "--reviewer-id", "reviewer")
        self.assertEqual(code, 0, review)
        self.assertNotIn("validation", review)
        self.assertEqual(self.store().list_run_validation_results(run_id), [])

    def test_subdirectory_repo_root_cannot_pass_a_broken_edit(self):
        task_id, run_id = self.started()
        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.cli(
            "submit", task_id, "author", "--evidence", "done", "--run-id", run_id,
            "--validate-repo-root", str(self.repo / "src"), "--enforce-validation",
        )
        self.assertEqual(code, 2, result)
        self.assertEqual(result["validation"]["status"], "FAILED")
        self.assertEqual(result["validation"]["record"]["artifacts"], ["app.py"])

    def test_declared_artifacts_extend_git_changes_and_must_exist(self):
        task_id, run_id = self.started()
        (self.repo / "src" / "app.py").write_text("def broken(:\n")
        code, result = self.submit(
            task_id, run_id, "--validate-artifact", "README.md", "--enforce-validation"
        )
        self.assertEqual(code, 2)
        self.assertEqual(result["validation"]["record"]["artifacts"], ["README.md", "src/app.py"])
        self.assertEqual(result["validation"]["record"]["artifact_source"], "git:HEAD+declared")
        (self.repo / "src" / "app.py").write_text("VALUE = 3\n")
        code, result = self.submit(
            task_id, run_id, "--validate-artifact", "src/nope.py", "--enforce-validation"
        )
        self.assertEqual(code, 2)
        self.assertEqual(result["validation"]["status"], "FAILED")

    def test_result_records_checkout_identity_and_command_count(self):
        task_id, run_id = self.started()
        (self.repo / "data" / "config.json").write_text('{"value": 5}\n')
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 0, result)
        snapshot = result["validation"]["record"]["result_snapshot"]
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.repo, capture_output=True, text=True
        ).stdout.strip()
        self.assertEqual(snapshot["checkout"], {"repo_root": str(self.repo.resolve()), "head": head})
        self.assertEqual(snapshot["commands_run"], 1)
        self.assertEqual(len(snapshot["artifact_syntax"]["checks"][0]["sha256"]), 64)

    def test_empty_tier_passes_but_shows_zero_commands(self):
        self.write_spec(quick=[])
        git(self.repo, "commit", "-q", "-am", "empty quick tier")
        task_id, run_id = self.started()
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 0, result)
        self.assertEqual(result["validation"]["status"], "PASSED")
        self.assertEqual(result["validation"]["commands_run"], 0)

    def test_bound_worktree_must_be_the_validated_root(self):
        code, created = self.cli("create", "--title", "bound")
        task_id = created["task"]["task_id"]
        contract_path = self.root / "bound.json"
        contract_path.write_text(json.dumps(contract()))
        self.cli("shape", task_id, "--contract-json", str(contract_path))
        self.cli("promote", task_id, "--actor", "operator")
        code, started = self.cli(
            "flow", "start", task_id, "--worker-id", "author", "--repo-root", str(self.repo),
            "--base-revision", "HEAD", "--require-worktree-binding",
        )
        self.assertEqual(code, 0, started)
        run_id = started["run_manifest"]["run_id"]
        other = self.root / "copy"
        other.mkdir()
        (other / "x.py").write_text("x = 1\n")
        code, result = self.cli(
            "submit", task_id, "author", "--evidence", "done", "--run-id", run_id,
            "--validate-repo-root", str(other), "--enforce-validation",
        )
        self.assertEqual(code, 2)
        self.assertEqual(result["validation"]["status"], "INCOMPLETE")
        self.assertEqual(
            result["validation"]["record"]["result_snapshot"]["tier"]["reason"],
            "repo_root_mismatch",
        )
        code, result = self.submit(task_id, run_id, "--enforce-validation")
        self.assertEqual(code, 0, result)

    def test_review_validation_runs_only_for_an_eligible_reviewer(self):
        task_id, run_id = self.started()
        args = ("--run-id", run_id, "--validate-repo-root", str(self.repo), "--enforce-validation")
        code, result = self.cli("flow", "review-start", task_id, "--reviewer-id", "reviewer", *args)
        self.assertEqual(result["step_result"]["code"], "NOT_REVIEWABLE")
        self.assertEqual(self.submit(task_id, run_id)[0], 0)
        code, result = self.cli("flow", "review-start", task_id, "--reviewer-id", "author", *args)
        self.assertEqual(result["step_result"]["code"], "SELF_REVIEW_FORBIDDEN")
        boundaries = [r["boundary"] for r in self.store().list_run_validation_results(run_id)]
        self.assertEqual(boundaries, ["MUTATION"])

    def test_option_misuse_is_refused_before_any_effect(self):
        task_id, run_id = self.started()
        code, result = self.cli(
            "submit", task_id, "author", "--evidence", "done", "--enforce-validation"
        )
        self.assertEqual((code, result["code"]), (2, "INVALID_VALIDATION_OPTIONS"))
        code, result = self.cli(
            "submit", task_id, "author", "--evidence", "done",
            "--validate-repo-root", str(self.repo),
        )
        self.assertEqual(result["step_result"]["code"], "VALIDATION_RUN_REQUIRED")
        self.assertEqual(self.store().get_task(task_id)["status"], "ACTIVE")


class ValidationRecordStorageTests(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.addCleanup(self.td.cleanup)
        self.path = Path(self.td.name) / "maps.db"

    def test_pre_existing_database_gains_table_and_records_are_immutable(self):
        store = TaskStore(self.path)
        with closing(sqlite3.connect(self.path)) as conn:
            conn.execute("DROP TABLE run_validation_results")
            conn.commit()
        self.assertEqual(TaskStore(self.path, read_only=True).list_run_validation_results("r"), [])
        store = TaskStore(self.path)  # reopening applies the additive schema
        self.assertEqual(store.list_run_validation_results("r"), [])
        refused = store.record_run_validation_result(
            "missing", boundary="MUTATION", tier="quick", status="PASSED", enforced=True,
            environment_spec_hash=None, artifact_source="declared", artifacts=[],
            result={}, recorded_by="w",
        )
        self.assertEqual(refused.code, "INVALID_VALIDATION_RESULT")
        with closing(sqlite3.connect(self.path)) as conn:
            sql = conn.execute(
                "SELECT group_concat(name) FROM sqlite_master WHERE type='trigger' "
                "AND tbl_name='run_validation_results'"
            ).fetchone()[0]
        self.assertIn("no_update", sql)
        self.assertIn("no_delete", sql)

    def test_stored_output_is_redacted(self):
        executor_calls = []

        def leaky(command, root):
            executor_calls.append(command)
            return CommandOutcome(command, True, 1, "token=sk-live-abcdef1234567890")

        td = Path(self.td.name)
        repo = td / "repo"
        (repo / "env").mkdir(parents=True)
        (repo / "README.md").write_text("r\n")
        (repo / "AGENTS.md").write_text("a\n")
        (repo / "env" / "spec.json").write_text(json.dumps(spec(quick=["check"])))
        store = TaskStore(self.path)
        task_id = store.create_task(title="redaction").task["task_id"]
        self.assertTrue(store.update_contract(task_id, contract()).ok)
        self.assertTrue(store.promote_ready(task_id, actor="operator").ok)
        from runtime.flow_start import flow_start

        run_id = flow_start(store, task_id, worker_id="author", repo_root=repo)[
            "run_manifest"
        ]["run_id"]
        result = flow_submit(
            store, task_id, "author", "done", run_id=run_id, repo_root=repo,
            artifacts=["README.md"], executor=leaky,
        )
        self.assertEqual(executor_calls, ["check"])
        stored = json.dumps(store.list_run_validation_results(run_id))
        self.assertNotIn("sk-live-abcdef1234567890", stored)
        self.assertEqual(result["validation"]["status"], "FAILED")


if __name__ == "__main__":
    unittest.main()
