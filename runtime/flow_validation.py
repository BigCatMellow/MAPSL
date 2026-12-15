"""Validation at the submit (mutation) and review-start (review) boundaries.

Both boundaries validate the same thing the same way (H4 / E4 / 6.5):

1. resolve the run's one recorded EnvironmentSpec (`run_environment_evidence`,
   via the existing `RunBoundValidator` resolver -- no file, fallback or
   synthesized spec);
2. parse each affected Python/JSON artifact in-process: Git changes since the
   run's `base_revision` (relative to the validated root) plus any declared
   paths, which must exist; a run bound to a worktree must be validated in
   that worktree;
3. run one declared tier -- `quick` at mutation; `normal` (or caller-chosen
   `full`) at review -- under one wall-clock budget;
4. append the result to `run_validation_results` *before* the step proceeds or
   is refused, so failing evidence is preserved.

Only `PASSED` is completed validation. `FAILED` means a check concretely
failed; `INCOMPLETE` means nothing conclusive ran (no bound spec, timeout,
unknown artifacts). Enforcement is chosen by the caller of the boundary
(`--enforce-validation`), never by task or database content; advisory callers
get the same record and a visible non-passing status.
"""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any, Callable, Sequence

from runtime.state import MutationResult, TaskStore
from runtime.environment import (
    changed_artifacts,
    check_artifact_syntax,
    deadline_executor,
    git_head,
)
from runtime.recovery.production import RunBoundValidator

MUTATION_TIER = "quick"
REVIEW_TIER_DEFAULT = "normal"
REVIEW_TIERS = ("quick", "normal", "full")
# Whole-boundary wall clock: the remaining budget is also each command's
# subprocess timeout (see `deadline_executor`).
BOUNDARY_BUDGET_SECONDS = {"quick": 120.0, "normal": 1800.0, "full": 3600.0}
# Stored per-command output tail; full output is not needed to act on a failure.
MAX_STORED_OUTPUT_CHARS = 4000


def _failed(step: str, result: MutationResult, **extra: Any) -> dict[str, Any]:
    payload = {
        "ok": False,
        "code": "FLOW_STEP_FAILED",
        "failed_step": step,
        "step_result": asdict(result),
    }
    payload.update(extra)
    return payload


def _trim_outputs(tier_result: dict[str, Any]) -> dict[str, Any]:
    result = tier_result.get("result")
    if not isinstance(result, dict):
        return tier_result
    trimmed = dict(tier_result)
    ran = []
    for outcome in result.get("ran", []):
        item = dict(outcome)
        output = str(item.get("output") or "")
        if len(output) > MAX_STORED_OUTPUT_CHARS:
            item["output"] = output[-MAX_STORED_OUTPUT_CHARS:]
            item["output_truncated"] = True
        ran.append(item)
    trimmed["result"] = {**result, "ran": ran}
    return trimmed


def _status(syntax: dict[str, Any], tier: dict[str, Any] | None) -> str:
    if syntax.get("complete") and not syntax.get("passed"):
        return "FAILED"
    if tier is None or not tier.get("attempted"):
        return "INCOMPLETE"
    if not tier.get("passed"):
        ran = (tier.get("result") or {}).get("ran", [])
        concrete = any(
            item.get("found") and item.get("returncode") not in (0, None) for item in ran
        )
        return "FAILED" if concrete else "INCOMPLETE"
    return "PASSED" if syntax.get("complete") else "INCOMPLETE"


def check_validation_run(
    store: TaskStore, task_id: str, run_id: str | None
) -> MutationResult | dict[str, Any]:
    """Return the run manifest, or a refusal, before anything executes."""

    if not run_id or not run_id.strip():
        return MutationResult(
            False,
            "VALIDATION_RUN_REQUIRED",
            "boundary validation needs an explicit run_id (the run whose spec is used)",
        )
    manifest = store.get_run_manifest(run_id.strip())
    if manifest is None:
        return MutationResult(False, "RUN_NOT_FOUND", f"{run_id} does not exist")
    if str(manifest["task_id"]) != task_id:
        return MutationResult(
            False, "VALIDATION_RUN_TASK_MISMATCH", "validation run belongs to another task"
        )
    return manifest


def validate_run_boundary(
    store: TaskStore,
    manifest: dict[str, Any],
    *,
    boundary: str,
    tier: str,
    repo_root: str | Path,
    artifacts: Sequence[str] | None,
    enforced: bool,
    recorded_by: str,
    executor: Callable[..., Any] | None = None,
    budget_seconds: float | None = None,
) -> dict[str, Any]:
    """Run and record one boundary validation; never raises for check failures."""

    run_id = str(manifest["run_id"])
    given = Path(repo_root)
    root = given.resolve() if given.is_dir() else given
    declared = tuple(dict.fromkeys(item for item in artifacts or () if item.strip()))
    checkout: dict[str, Any] = {
        "repo_root": str(root),
        "head": git_head(root) if root.is_dir() else None,
    }
    bound_root = (manifest.get("worktree") or {}).get("repo_root")
    mismatch = False
    if bound_root:
        checkout["bound_repo_root"] = bound_root
        mismatch = str(root) != str(Path(bound_root).resolve())

    if not root.is_dir():
        source, paths = "no_repo_root", None
    else:
        git_source, git_changed = changed_artifacts(
            root, base_revision=manifest.get("base_revision")
        )
        if git_changed is None and git_source == "git_unavailable" and declared:
            # Not a Git checkout: the caller's declaration is the only source.
            source, paths = "declared", declared
        elif git_changed is None:
            source, paths = git_source, None
        else:
            # Declared paths extend, never replace, what Git reports.
            source = git_source + ("+declared" if declared else "")
            paths = tuple(sorted(set(git_changed) | set(declared)))

    tier_result: dict[str, Any]
    if mismatch:
        syntax = {
            "complete": False,
            "passed": False,
            "checks": [],
            "reason": "repo_root differs from the run's bound worktree",
        }
        tier_result = {"attempted": False, "reason": "repo_root_mismatch"}
    else:
        syntax = (
            check_artifact_syntax(root, paths, must_exist=declared).to_dict()
            if root.is_dir()
            else {"complete": False, "passed": False, "checks": [], "reason": "no_repo_root"}
        )
        if syntax["complete"] and not syntax["passed"]:
            # Stop at the first concrete failure, as tiers do between commands.
            tier_result = {"attempted": False, "reason": "artifact_syntax_failed"}
        else:
            budget = (
                budget_seconds if budget_seconds is not None else BOUNDARY_BUDGET_SECONDS[tier]
            )
            validator = RunBoundValidator(
                environment_reader=store,
                repo_root=root,
                tier=tier,
                tier_budget_seconds=budget,
                tick_budget_seconds=budget,
                max_validations=1,
                executor=deadline_executor(budget, executor=executor),
            )
            tier_result = _trim_outputs(validator.validate_for_run(run_id))
    # Visible so an empty declared tier is distinguishable from a real run.
    commands_run = len((tier_result.get("result") or {}).get("ran", []))

    status = _status(syntax, tier_result)
    spec_hash = tier_result.get("environment_spec_hash")
    recorded = store.record_run_validation_result(
        run_id,
        boundary=boundary,
        tier=tier,
        status=status,
        enforced=enforced,
        environment_spec_hash=spec_hash if isinstance(spec_hash, str) else None,
        artifact_source=source,
        artifacts=paths,
        result={
            "checkout": checkout,
            "artifact_syntax": syntax,
            "tier": tier_result,
            "commands_run": commands_run,
        },
        recorded_by=recorded_by,
    )
    return {
        "recorded": recorded.ok,
        "record": recorded.task if recorded.ok else asdict(recorded),
        "status": status,
        "passed": status == "PASSED",
        "enforced": enforced,
        "boundary": boundary,
        "tier": tier,
        "run_id": run_id,
        "commands_run": commands_run,
        "blocks": enforced and (status != "PASSED" or not recorded.ok),
    }


def flow_submit(
    store: TaskStore,
    task_id: str,
    worker_id: str,
    evidence: str,
    *,
    run_id: str | None,
    repo_root: str | Path,
    artifacts: Sequence[str] = (),
    enforce: bool = False,
    executor: Callable[..., Any] | None = None,
    budget_seconds: float | None = None,
) -> dict[str, Any]:
    """`maps submit --validate-repo-root`: validate the edit, then submit.

    An enforced non-PASSED result refuses before the submission transaction;
    the task stays ACTIVE with the same claimant, so fixing and resubmitting is
    an ordinary retry. Advisory results never change the submission outcome.
    """

    manifest = check_validation_run(store, task_id, run_id)
    if isinstance(manifest, MutationResult):
        return _failed("mutation_validation", manifest)
    task = store.get_task(task_id)
    if task is None:
        return _failed("submit", MutationResult(False, "NOT_FOUND", f"{task_id} does not exist"))
    if task["status"] != "ACTIVE" or task["claimed_by"] != worker_id:
        return _failed(
            "submit",
            MutationResult(False, "NOT_CLAIM_OWNER", "submission requires the active claimant"),
        )
    if str(manifest["worker_id"]) != worker_id:
        return _failed(
            "mutation_validation",
            MutationResult(
                False,
                "SUBMISSION_RUN_WORKER_MISMATCH",
                "explicit submission run belongs to another worker",
            ),
        )

    validation = validate_run_boundary(
        store,
        manifest,
        boundary="MUTATION",
        tier=MUTATION_TIER,
        repo_root=repo_root,
        artifacts=artifacts or None,
        enforced=enforce,
        recorded_by=worker_id,
        executor=executor,
        budget_seconds=budget_seconds,
    )
    if validation["blocks"]:
        return _failed(
            "mutation_validation",
            MutationResult(
                False,
                "VALIDATION_BLOCKED_SUBMISSION",
                f"enforced {MUTATION_TIER} validation is {validation['status']}; "
                "fix the edit and resubmit",
            ),
            validation=validation,
        )
    submitted = store.submit_task(task_id, worker_id, evidence, run_id=manifest["run_id"])
    if not submitted.ok:
        return _failed("submit", submitted, validation=validation)
    return {
        "ok": True,
        "code": "FLOW_SUBMITTED",
        "task_id": task_id,
        "submission": asdict(submitted),
        "validation": validation,
    }
