from __future__ import annotations

from contextlib import closing
import json
import re
import sqlite3
from typing import Any, Mapping

from runtime.harness.config_ref import snapshot_digest_matches

from .common import MutationResult, iso_z, utc_now
from .observability import redact_sensitive_text

_SHA256 = re.compile(r"[0-9a-f]{64}")


class HarnessConfigBindingMixin:
    """Immutable run-scoped binding of harness configuration identity.

    Binds by explicit run_id only. Evidence about which effective configuration
    a guarded harness operation used; never ownership, lease, or policy authority.
    """

    def bind_run_harness_config(
        self,
        run_id: str,
        *,
        config: Mapping[str, Any],
        operation: str,
        adapter_id: str,
        bound_by: str,
    ) -> MutationResult:
        run_id = str(run_id).strip()
        operation = str(operation).strip()
        adapter_id = str(adapter_id).strip()
        bound_by = str(bound_by).strip()
        digest = config.get("sha256") if isinstance(config, Mapping) else None
        if not run_id or not operation or not adapter_id or not bound_by:
            return MutationResult(
                False,
                "INVALID_HARNESS_CONFIG_BINDING",
                "run_id, operation, adapter_id and bound_by are required",
            )
        if not isinstance(digest, str) or not _SHA256.fullmatch(digest):
            return MutationResult(
                False,
                "INVALID_HARNESS_CONFIG_BINDING",
                "config.sha256 must be a lowercase 64-hex digest",
            )
        if not snapshot_digest_matches(dict(config)):
            return MutationResult(
                False,
                "HARNESS_CONFIG_DIGEST_MISMATCH",
                "config.sha256 does not match the canonical hash of its contents",
            )
        snapshot = json.dumps(
            dict(config), sort_keys=True, separators=(",", ":"), ensure_ascii=False
        )
        if redact_sensitive_text(snapshot) != snapshot:
            return MutationResult(
                False,
                "SENSITIVE_HARNESS_CONFIG",
                "harness configuration contains text that must not be persisted",
            )
        with closing(self._connect()) as conn:
            conn.execute("BEGIN IMMEDIATE")
            if (
                conn.execute(
                    "SELECT 1 FROM run_manifests WHERE run_id = ?", (run_id,)
                ).fetchone()
                is None
            ):
                return MutationResult(False, "RUN_NOT_FOUND", f"{run_id} does not exist")
            existing = conn.execute(
                "SELECT config_sha256 FROM run_harness_config_bindings WHERE run_id = ?",
                (run_id,),
            ).fetchone()
            if existing is not None:
                if existing["config_sha256"] == digest:
                    return MutationResult(True, "HARNESS_CONFIG_ALREADY_BOUND", run_id)
                return MutationResult(
                    False,
                    "HARNESS_CONFIG_CONFLICT",
                    f"{run_id} is already bound to a different harness configuration",
                )
            conn.execute(
                """
                INSERT INTO run_harness_config_bindings(
                    run_id, config_sha256, config_snapshot, operation,
                    adapter_id, bound_by, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (run_id, digest, snapshot, operation, adapter_id, bound_by, iso_z(utc_now())),
            )
            conn.commit()
        return MutationResult(True, "HARNESS_CONFIG_BOUND", run_id)

    def get_run_harness_config_binding(self, run_id: str) -> dict[str, Any] | None:
        try:
            with closing(self._connect()) as conn:
                row = conn.execute(
                    "SELECT * FROM run_harness_config_bindings WHERE run_id = ?",
                    (run_id,),
                ).fetchone()
        except sqlite3.OperationalError:
            # Read-only open of a pre-L6 database: no binding evidence exists.
            return None
        if row is None:
            return None
        record = dict(row)
        record["config_snapshot"] = json.loads(record["config_snapshot"])
        return record

    def trace_task(self, task_id: str) -> dict[str, Any] | None:
        """Extend the read-only trace with exact-run harness config bindings."""

        trace = super().trace_task(task_id)
        if trace is None:
            return None
        for run in trace.get("runs", []):
            binding = self.get_run_harness_config_binding(run["run_id"])
            if binding is not None:
                run["harness_config_hash"] = "sha256:" + binding["config_sha256"]
                run["harness_config"] = {
                    "sha256": binding["config_sha256"],
                    "snapshot": binding["config_snapshot"],
                    "operation": binding["operation"],
                    "adapter_id": binding["adapter_id"],
                    "bound_by": binding["bound_by"],
                    "bound_at": binding["created_at"],
                }
        return trace
