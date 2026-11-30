from __future__ import annotations

import json
import sqlite3

from runtime.outcome_lesson_candidate import (
    OutcomeLessonCandidateError,
    build_outcome_lesson_candidate,
)


def _outcome_id(record):
    refs = [ref[8:] for ref in record["source_refs"] if ref.startswith("outcome:")]
    if len(refs) != 1 or not refs[0].isascii() or not refs[0].isdigit():
        return None
    # SQLite INTEGER IDs are signed 64-bit. Reject unbounded input before int().
    if len(refs[0]) > 19:
        return None
    value = int(refs[0])
    return value if 0 < value <= 9223372036854775807 else None


class CanonicalLessonSource:
    """Bounded canonical evidence loaded on the caller's transaction.

    Implements the existing candidate builder's source interface using one
    batch query. Supersession uses an indexed existence lookup per source.
    """

    def __init__(self, conn: sqlite3.Connection, lessons):
        ids = sorted({
            value for lesson in lessons
            if lesson["source_kind"] == "TASK_OUTCOME"
            and (value := _outcome_id(lesson)) is not None
        })
        self.outcomes = {}
        self.tasks = {}
        self.runs = {}
        self.corrections = {}
        if not ids:
            return
        rows = conn.execute(
            """
            SELECT o.*, t.status AS source_task_status, r.task_id AS run_task_id,
                (SELECT c.id FROM task_outcomes c
                 WHERE c.supersedes_outcome_id = o.id LIMIT 1) AS correction_id
            FROM task_outcomes o
            LEFT JOIN tasks t ON t.task_id = o.task_id
            LEFT JOIN run_manifests r ON r.run_id = o.run_id
            WHERE o.id IN (SELECT value FROM json_each(?))
            """,
            (json.dumps(ids),),
        ).fetchall()
        for row in rows:
            outcome = dict(row)
            self.outcomes[row["id"]] = outcome
            if row["source_task_status"] is not None:
                self.tasks[row["task_id"]] = {"status": row["source_task_status"]}
            if row["run_task_id"] is not None:
                self.runs[row["run_id"]] = {"task_id": row["run_task_id"]}
            if row["correction_id"] is not None:
                self.corrections.setdefault(row["task_id"], []).append({
                    "id": row["correction_id"], "supersedes_outcome_id": row["id"],
                })

    def get_outcome(self, outcome_id):
        return self.outcomes.get(outcome_id)

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def get_run_manifest(self, run_id):
        return self.runs.get(run_id)

    def list_outcomes(self, task_id):
        # The builder consumes this history only to detect supersession.
        return self.corrections.get(task_id, [])

    def rejection(self, lesson):
        if lesson["source_kind"] != "TASK_OUTCOME":
            return None
        outcome_id = _outcome_id(lesson)
        if outcome_id is None:
            return "missing or invalid exact outcome reference"
        try:
            candidate = build_outcome_lesson_candidate(
                self, outcome_id, claim=lesson["claim"],
                applicability=lesson["applicability"], created_by=lesson["created_by"],
                created_at=lesson["created_at"],
            )
        except OutcomeLessonCandidateError as exc:
            return str(exc)
        if candidate["source_refs"] != lesson["source_refs"]:
            return "saved source references differ from canonical evidence"
        return None
