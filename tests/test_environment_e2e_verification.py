"""Reproduce E1–E3 against local Git checkouts and the production CLI."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from runtime.environment import (
    CompatibilityState,
    EnvironmentSpecError,
    NetworkMode,
    evaluate_environment_compatibility,
    inspect_local_environment,
    load_environment_spec,
    parse_environment_spec,
)
from runtime.state import TaskStore
from runtime.smoke import smoke_contract


ROOT = Path(__file__).resolve().parents[1]
SPEC = Path("runtime/environment/specs/maps-runtime-ci.json")
DEPENDENCY = Path("runtime/requirements.txt")
INSTALLER = Path("scripts/install_maps.sh")
WORKFLOW = ROOT / ".github/workflows/migration-coverage.yml"


def git(checkout, *args):
    return subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false",
         "-c", "user.name=Fixture", "-c", "user.email=fixture@example.org", *args],
        cwd=checkout, text=True, capture_output=True, check=True,
    ).stdout.strip()


class EnvironmentVerificationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "original"
        self.rebuilt = self.root / "reconstructed"
        self.source.mkdir()
        # Use the repository's actual inputs, including uncommitted changes
        # during development. Both checkouts have an independent Git directory.
        for relative in (SPEC, DEPENDENCY, INSTALLER, Path("README.md"), Path("AGENTS.md")):
            target = self.source / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)
        git(self.source, "init", "--quiet")
        git(self.source, "add", ".")
        git(self.source, "commit", "--quiet", "-m", "Local CI inputs")
        self.revision = git(self.source, "rev-parse", "HEAD")
        git(self.root, "clone", "--quiet", "--no-local", str(self.source), str(self.rebuilt))

        # CI provides a command named python. Expose a real interpreter under
        # that name on developer machines which only provide python3.
        self.bin_dir = self.root / "bin"
        self.bin_dir.mkdir()
        interpreter = shutil.which("python3.12") or sys.executable
        (self.bin_dir / "python").symlink_to(interpreter)
        env = patch.dict(os.environ, {
            "PATH": str(self.bin_dir) + os.pathsep + os.environ["PATH"],
            "CI_FIXTURE_TOKEN": "disposable-value-391",
        })
        env.start()
        self.addCleanup(env.stop)
        self.spec = load_environment_spec(self.source / SPEC)

    def test_shipped_declaration_matches_ci_and_installer_preview(self):
        workflow = WORKFLOW.read_text()
        ci_installs = [
            line.strip() for line in workflow.splitlines()
            if line.strip().startswith("python -m pip install ")
        ]
        self.assertEqual(list(self.spec.setup_commands), ci_installs)
        self.assertIn(f"python-version: '{self.spec.runtimes['python']}'", workflow)
        self.assertEqual(set(self.spec.required_tools), {"python", "git", "bash"})
        self.assertEqual(self.spec.dependency_inputs, (DEPENDENCY.as_posix(),))
        self.assertTrue(self.spec.repository.require_clean_worktree)
        installer_commands = [cmd for cmd in self.spec.validation.full if cmd.startswith("bash ")]
        self.assertEqual(installer_commands, [f"bash -n {INSTALLER}", f"bash {INSTALLER}"])
        for checkout in (self.source, self.rebuilt):
            loaded = load_environment_spec(checkout / SPEC)
            self.assertEqual(loaded.sha256, self.spec.sha256)
            for command in installer_commands:
                self.assertIn(command, workflow)
                subprocess.run(shlex.split(command), cwd=checkout, check=True, capture_output=True)
            self.assertEqual(git(checkout, "status", "--porcelain"), "")
        equivalent = json.loads((self.rebuilt / SPEC).read_text())
        equivalent["required_tools"].reverse()
        self.assertEqual(parse_environment_spec(equivalent).sha256, self.spec.sha256)

    def test_credentials_are_only_declared_names_and_availability(self):
        raw = json.loads((self.rebuilt / SPEC).read_text())
        raw["secrets"]["required_names"] = ["CI_FIXTURE_TOKEN"]
        spec = parse_environment_spec(raw)
        for availability in (None, True, False):
            observed = inspect_local_environment(
                spec, repo_root=self.rebuilt, secret_availability={"CI_FIXTURE_TOKEN": availability}
            )
            self.assertIs(observed.secret_availability["CI_FIXTURE_TOKEN"], availability)
            self.assertNotIn(os.environ["CI_FIXTURE_TOKEN"], json.dumps([spec.to_dict(), observed.to_dict()]))
        raw["secrets"]["values"] = {"CI_FIXTURE_TOKEN": os.environ["CI_FIXTURE_TOKEN"]}
        with self.assertRaises(EnvironmentSpecError):
            parse_environment_spec(raw)

    def test_reconstructed_identity_and_controlled_changes(self):
        if self.spec.runtimes["python"] != subprocess.check_output(
            ["python", "-c", "import sys; print('%s.%s' % sys.version_info[:2])"], text=True
        ).strip():
            self.skipTest("the compatible baseline requires the CI Python version")
        first = inspect_local_environment(
            self.spec, repo_root=self.source, network_mode=NetworkMode.REQUIRED_GENERAL,
            now=lambda: datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        second = inspect_local_environment(
            self.spec, repo_root=self.rebuilt, network_mode=NetworkMode.REQUIRED_GENERAL,
            now=lambda: datetime(2026, 1, 2, tzinfo=timezone.utc),
        )
        self.assertNotEqual(first.observed_at, second.observed_at)
        self.assertEqual(first.sha256, second.sha256)
        self.assertEqual(second.repo_revision, self.revision)
        self.assertEqual(
            second.dependency_hashes[DEPENDENCY.as_posix()],
            hashlib.sha256((ROOT / DEPENDENCY).read_bytes()).hexdigest(),
        )
        self.assertEqual(git(self.rebuilt, "rev-parse", "HEAD"), self.revision)

        def compare(observed, state, reason=None):
            report = evaluate_environment_compatibility(self.spec, observed, reference=first)
            self.assertEqual(report.state, state, report.reasons)
            if reason:
                self.assertIn(reason, report.reasons)

        compare(second, CompatibilityState.COMPATIBLE)
        compare(inspect_local_environment(self.spec, repo_root=self.rebuilt),
                CompatibilityState.UNKNOWN, "NETWORK_MODE_UNKNOWN")
        dep = self.rebuilt / DEPENDENCY
        with dep.open("ab") as stream:
            stream.write(b"\n# controlled change\n")
        changed = inspect_local_environment(self.spec, repo_root=self.rebuilt,
                                            network_mode=NetworkMode.REQUIRED_GENERAL)
        compare(changed, CompatibilityState.DRIFTED, f"DEPENDENCY_INPUT_CHANGED:{DEPENDENCY}")
        dep.unlink()
        missing = inspect_local_environment(self.spec, repo_root=self.rebuilt,
                                            network_mode=NetworkMode.REQUIRED_GENERAL)
        compare(missing, CompatibilityState.INCOMPATIBLE, f"DEPENDENCY_INPUT_MISSING:{DEPENDENCY}")

    def test_fresh_cli_binds_only_contracted_runs_and_preserves_authority(self):
        db = self.root / "tasks.db"
        store = TaskStore(db)
        expected = inspect_local_environment(load_environment_spec(self.rebuilt / SPEC), repo_root=self.rebuilt)
        for contracted in (True, False):
            with self.subTest(contracted=contracted):
                task_id = "TASK-CONTRACTED" if contracted else "TASK-LEGACY"
                shaped = smoke_contract()
                shaped["output_paths"] = [f"scratch/{task_id}.txt"]
                if contracted:
                    shaped["environment"] = {"spec_ref": SPEC.as_posix(), "max_age_seconds": 600}
                self.assertTrue(store.create_task(task_id=task_id).ok)
                self.assertTrue(store.update_contract(task_id, shaped).ok)
                self.assertTrue(store.promote_ready(task_id, actor="tester").ok)
                result = subprocess.run(
                    [sys.executable, "-m", "runtime.cli", "--db", str(db), "flow", "start",
                     task_id, "--worker-id", "worker", "--repo-root", str(self.source),
                     "--base-revision", self.revision, "--require-worktree-binding"],
                    cwd=ROOT, text=True, capture_output=True, check=True,
                )
                payload = json.loads(result.stdout)
                self.assertEqual(payload["code"], "FLOW_STARTED")
                manifest = payload["run_manifest"]
                self.assertEqual(manifest["worktree"]["head_revision"], self.revision)
                run_id = manifest["run_id"]
                rows = store.list_run_environment_evidence(run_id)
                if not contracted:
                    self.assertEqual(rows, [])
                    continue
                [row] = rows
                self.assertEqual((row["run_id"], row["spec_ref"]), (run_id, SPEC.as_posix()))
                self.assertEqual(row["environment_spec_hash"], self.spec.sha256)
                self.assertEqual(row["spec_snapshot"], self.spec.to_dict())
                self.assertEqual(row["fingerprint_sha256"], expected.sha256)
                self.assertEqual(row["fingerprint_snapshot"]["repo_revision"], manifest["base_revision"])
                self.assertEqual(row["fingerprint_snapshot"]["dependency_hashes"], {
                    DEPENDENCY.as_posix(): hashlib.sha256((self.rebuilt / DEPENDENCY).read_bytes()).hexdigest()
                })
                self.assertNotIn(os.environ["CI_FIXTURE_TOKEN"], json.dumps(row))
                authority = store.get_task(task_id)
                self.assertEqual((authority["status"], authority["claimed_by"]), ("ACTIVE", "worker"))
                recorded = store.record_run_environment_evidence(
                    run_id, spec=self.spec, fingerprint=expected, spec_ref=SPEC.as_posix(), recorded_by="observer",
                )
                self.assertTrue(recorded.ok, recorded.message)
                self.assertEqual(store.get_task(task_id), authority)
                self.assertEqual(store.get_run_manifest(run_id), manifest)


if __name__ == "__main__":
    unittest.main()
