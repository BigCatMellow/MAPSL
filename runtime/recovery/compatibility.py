"""Compare a selected local hcom resume target with its immutable run evidence."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

from runtime.environment import (
    EnvironmentFingerprint,
    evaluate_environment_compatibility,
    inspect_local_environment,
    parse_environment_spec,
)


def _unknown(reason: str) -> dict[str, Any]:
    return {"state": "UNKNOWN", "compatible": False, "reasons": [reason]}


class RecoveryCompatibility:
    def __init__(self, reader: Any, repo_root: str | Path | None):
        self.reader = reader
        self.repo_root = repo_root

    def check(
        self,
        run_id: str | None,
        task: Mapping[str, Any],
        session: Mapping[str, Any],
    ) -> dict[str, Any] | None:
        """Return None only for the legacy path without an environment binding."""
        contract = task.get("environment")
        if contract is None:
            return None
        if self.repo_root is None:
            return {"state": "NO_CHECKOUT_SUPPLIED", "compatible": False, "reasons": []}
        session_id = session.get("session_id")
        project_id = task.get("project_id")
        try:
            # An older incident may lack a run ID even though its provider
            # session has a durable link. Only an exact reverse lookup can bind it.
            linked_run = (
                self.reader.resolve_session_run(project_id, "hcom", session_id)
                if project_id and session_id else None
            )
            if linked_run and run_id and run_id != linked_run:
                return _unknown("SESSION_RUN_MISMATCH")
            run_id = run_id or linked_run
            if not run_id:
                return _unknown("RUN_BINDING_UNAVAILABLE")
            manifest = self.reader.get_run_manifest(run_id)
            rows = self.reader.list_run_environment_evidence(run_id)
        except Exception:
            return _unknown("RUN_EVIDENCE_UNAVAILABLE")
        if (
            not isinstance(manifest, Mapping)
            or manifest.get("run_id") != run_id
            or manifest.get("task_id") != task.get("task_id")
            or manifest.get("worker_id") != task.get("claimed_by")
        ):
            return _unknown("RUN_OWNER_MISMATCH")
        if rows == []:
            return _unknown("RUN_EVIDENCE_MISSING")
        if not isinstance(rows, list) or not all(isinstance(row, Mapping) for row in rows):
            return _unknown("RUN_EVIDENCE_INVALID")

        try:
            lineage = self.reader.resolve_run_session(run_id)
        except Exception:
            return _unknown("RUN_BINDING_UNAVAILABLE")
        current = lineage.get("current") if isinstance(lineage, Mapping) else None
        if (
            not isinstance(current, Mapping)
            or lineage.get("state") != "EXPLICIT"
            or not session_id
            or linked_run != run_id
            or current.get("run_id") != run_id
            or current.get("project_id") != project_id
            or current.get("adapter_id") != "hcom"
            or current.get("session_id") != session_id
        ):
            return _unknown("SESSION_BINDING_UNAVAILABLE")

        name = session.get("name")
        directory = session.get("directory")
        if (
            not isinstance(name, str)
            or not name
            or ":" in name
            or not isinstance(directory, str)
            or not Path(directory).is_absolute()
        ):
            return _unknown("TARGET_DIRECTORY_UNAVAILABLE")
        try:
            target = Path(directory).resolve(strict=True)
            selected = Path(self.repo_root).resolve(strict=True)
            if not target.is_dir():
                return _unknown("TARGET_DIRECTORY_UNAVAILABLE")
            if target != selected:
                return _unknown("TARGET_DIRECTORY_MISMATCH")
        except (OSError, RuntimeError, ValueError):
            return _unknown("TARGET_DIRECTORY_UNAVAILABLE")

        # Repeated identical observations are harmless. Picking the newest
        # conflicting reference could approve precisely the drift being tested.
        try:
            reference = None
            for row in rows:
                spec = parse_environment_spec(row["spec_snapshot"])
                observed = EnvironmentFingerprint.from_snapshot(row["fingerprint_snapshot"])
                if (
                    row["run_id"] != run_id
                    or row["environment_spec_hash"] != spec.sha256
                    or observed.environment_spec_hash != spec.sha256
                    or row["fingerprint_sha256"] != observed.sha256
                ):
                    return _unknown("RUN_EVIDENCE_INVALID")
                if row["spec_ref"] != contract["spec_ref"]:
                    return _unknown("RUN_SPEC_REFERENCE_MISMATCH")
                if reference is not None and reference.sha256 != observed.sha256:
                    return _unknown("RUN_EVIDENCE_AMBIGUOUS")
                reference = observed
        except (AttributeError, KeyError, TypeError, ValueError):
            return _unknown("RUN_EVIDENCE_INVALID")

        try:
            fingerprint = inspect_local_environment(spec, repo_root=target)
            result = evaluate_environment_compatibility(spec, fingerprint, reference=reference)
        except Exception:
            return _unknown("TARGET_INSPECTION_UNAVAILABLE")
        return {
            **result.to_dict(),
            "run_id": run_id,
            "session_id": session_id,
            "target_directory": str(target),
        }
