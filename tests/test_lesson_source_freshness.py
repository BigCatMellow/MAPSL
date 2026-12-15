from contextlib import closing
from datetime import timedelta
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from runtime.context_builder import build_context_plan
from runtime.outcome_lesson_candidate import build_outcome_lesson_candidate
from runtime.smoke import smoke_contract
from runtime.state import TaskStore
from runtime.state.common import iso_z, utc_now
from runtime.state.lesson_source import CanonicalLessonSource


class LessonSourceFreshnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'AGENTS.md').write_text('Fixture authority only.\n')
        self.store = TaskStore(self.root / 'state.sqlite')
        self.now = utc_now()
        for task_id in ('SOURCE', 'CONSUMER'):
            self.check(self.store.create_task(task_id=task_id))
            self.check(self.store.update_contract(task_id, smoke_contract()))
        self.check(self.store.promote_ready('SOURCE', actor='shaper'))
        self.check(self.store.claim_task('SOURCE', 'smoke-owner'))
        self.run_id = self.check(self.store.create_run_manifest(
            'SOURCE', 'smoke-owner', repo_root=self.root, created_by='smoke-owner',
        ))['run_id']
        self.check(self.store.submit_task('SOURCE', 'smoke-owner', 'proof', run_id=self.run_id))
        self.check(self.store.claim_review('SOURCE', 'reviewer'))
        self.check(self.store.record_review('SOURCE', 'reviewer', 'APPROVED', 'fixture checked'))
        self.outcome = self.check(self.store.record_outcome(
            'SOURCE', 'FAILURE', source='fixture', run_id=self.run_id,
        ))['outcome_record']['id']
        self.record = build_outcome_lesson_candidate(
            self.store, self.outcome, claim='Verify the original evidence.',
            applicability={'global': True, 'project_ids': [], 'task_types': [], 'risk_levels': [], 'path_prefixes': []},
            created_by='observer', created_at=iso_z(utc_now()),
        )
        self.check(self.store.record_operational_lesson_candidate(self.record, created_by='observer'))
        self.lesson_id = self.record['lesson_id']
        self.now = utc_now()
        self.context = {'project_id': 'default', 'task_type': 'IMPLEMENTATION', 'risk': 'MEDIUM', 'paths': []}

    def check(self, result):
        self.assertTrue(result.ok, result)
        return result.task

    def promote(self, lesson_id=None):
        return self.store.promote_operational_lesson(
            lesson_id or self.lesson_id, decision_ref='fixture:approval', promoted_by='operator',
            starts_at=iso_z(self.now), review_at=iso_z(self.now + timedelta(days=2)),
        )

    def correct(self, store=None):
        return (store or self.store).record_outcome(
            'SOURCE', 'SUCCESS', source='correction', supersedes_outcome_id=self.outcome,
        )

    def project(self):
        return self.store.project_operational_lessons(self.context, at=iso_z(utc_now()))

    def test_correction_before_promotion_refuses_without_decision(self):
        self.check(self.correct())
        result = self.promote()
        self.assertEqual(result.code, 'LESSON_SOURCE_INVALID')
        self.assertFalse(result.ok)
        self.assertEqual(self.store.list_operational_lesson_decisions(self.lesson_id), [])
        self.assertEqual(self.project()['projected'], [])

    def test_correction_after_promotion_withholds_without_changing_history_or_authority(self):
        self.check(self.promote())
        before = build_context_plan(self.store, 'CONSUMER', repo_root=self.root)
        self.assertEqual(before['guidance'][0]['authority'], 'GUIDANCE_ONLY')
        history = self.store.list_operational_lesson_decisions(self.lesson_id)
        task = self.store.get_task('CONSUMER')
        self.check(self.correct())
        after = build_context_plan(self.store, 'CONSUMER', repo_root=self.root)
        self.assertEqual(after['guidance'], [])
        self.assertEqual(after['withheld_guidance'][0]['reason'], 'SOURCE_EVIDENCE_INVALID')
        self.assertEqual(before['boundaries'], after['boundaries'])
        self.assertEqual(self.store.get_task('CONSUMER'), task)
        self.assertEqual(self.store.list_operational_lesson_decisions(self.lesson_id), history)
        self.assertEqual(self.store.list_active_operational_lessons()[0]['lesson_id'], self.lesson_id)
        self.check(self.store.retire_operational_lesson(
            self.lesson_id, decision_ref='fixture:retire', retired_by='operator', retired_at=iso_z(utc_now()),
        ))
        self.assertEqual(self.store.get_operational_lesson(self.lesson_id)['status'], 'RETIRED')

    def test_unrelated_observation_and_non_outcome_guidance_remain_eligible(self):
        self.check(self.store.record_outcome('SOURCE', 'SUCCESS', source='independent observation'))
        self.check(self.promote())
        other = dict(self.record, lesson_id='OTHER', source_kind='OPERATOR_OBSERVATION', source_refs=['operator:observation'])
        self.check(self.store.record_operational_lesson_candidate(other, created_by='observer'))
        self.check(self.promote('OTHER'))
        self.assertEqual(len(self.project()['projected']), 2)

    def test_invalid_source_bindings_refuse_and_legacy_active_records_are_withheld(self):
        invalid_refs = [
            ['outcome:999999'], ['outcome:-1'], ['outcome:' + '9' * 100],
            [f'outcome:{self.outcome}'],
            [ref for ref in self.record['source_refs'] if not ref.startswith('run:')],
            [ref.replace('task:SOURCE', 'task:OTHER') for ref in self.record['source_refs']],
            [ref.replace('run:' + self.run_id, 'run:missing') for ref in self.record['source_refs']],
            [ref if not ref.startswith('task-revision-sha256:') else 'task-revision-sha256:' + '0' * 64 for ref in self.record['source_refs']],
        ]
        for index, refs in enumerate(invalid_refs):
            with self.subTest(refs=refs):
                record = dict(self.record, lesson_id=f'INVALID-{index}', source_refs=refs)
                self.check(self.store.record_operational_lesson_candidate(record, created_by='observer'))
                self.assertEqual(self.promote(record['lesson_id']).code, 'LESSON_SOURCE_INVALID')
                # Simulate an already-promoted record from the previous release.
                with closing(self.store._connect()) as conn:
                    conn.execute(
                        'INSERT INTO operational_lesson_decisions(lesson_id, decision_kind, decision_payload, decided_by, decided_at, created_at) VALUES (?, ?, ?, ?, ?, ?)',
                        (record['lesson_id'], 'PROMOTE', json.dumps({'decision_ref': 'legacy:approval', 'promoted_by': 'operator', 'starts_at': iso_z(self.now), 'review_at': iso_z(self.now + timedelta(days=2)), 'expires_at': None}), 'operator', iso_z(self.now), iso_z(self.now)),
                    )
        self.assertEqual(self.project()['projected'], [])
        self.assertEqual(len(self.project()['withheld']), len(invalid_refs))

    def test_nullable_run_outcome_still_admits(self):
        outcome_id = self.check(self.store.record_outcome('SOURCE', 'SUCCESS', source='historical observation'))['outcome_record']['id']
        record = build_outcome_lesson_candidate(
            self.store, outcome_id, claim='Preserve historical observations.', applicability=self.record['applicability'],
            created_by='observer', created_at=iso_z(utc_now()),
        )
        self.check(self.store.record_operational_lesson_candidate(record, created_by='observer'))
        self.check(self.promote(record['lesson_id']))
        self.assertEqual(self.project()['projected'][0]['source_refs'], record['source_refs'])

    def test_correction_writer_waits_for_promotion_transaction(self):
        checked_source = threading.Event()
        allow_promotion = threading.Event()
        correction_started = threading.Event()
        correction_done = threading.Event()
        results = {}
        original = CanonicalLessonSource.rejection
        other = TaskStore(self.store.db_path)

        def pause(source, lesson):
            reason = original(source, lesson)
            checked_source.set()
            self.assertTrue(allow_promotion.wait(5))
            return reason

        def promote():
            results['promotion'] = self.promote()

        def correct():
            correction_started.set()
            results['correction'] = self.correct(other)
            correction_done.set()

        with patch.object(CanonicalLessonSource, 'rejection', pause):
            promotion = threading.Thread(target=promote)
            correction = threading.Thread(target=correct)
            promotion.start()
            try:
                self.assertTrue(checked_source.wait(5))
                correction.start()
                self.assertTrue(correction_started.wait(5))
                self.assertFalse(correction_done.wait(0.1))
            finally:
                allow_promotion.set()
                promotion.join(5)
                correction.join(5)
        self.assertFalse(promotion.is_alive() or correction.is_alive())
        self.check(results['promotion'])
        self.check(results['correction'])
        self.assertEqual(self.project()['projected'], [])

    def test_promotion_waits_for_prior_correction_and_then_refuses(self):
        started = threading.Event()
        finished = threading.Event()
        results = []

        def promote():
            started.set()
            results.append(self.promote())
            finished.set()

        with closing(self.store._connect()) as conn:
            conn.execute('BEGIN IMMEDIATE')
            conn.execute(
                "INSERT INTO task_outcomes(task_id, outcome_status, actor_class, source, task_revision, supersedes_outcome_id, created_at) "
                "SELECT task_id, 'SUCCESS', 'SYSTEM', 'correction fixture', task_revision, id, created_at FROM task_outcomes WHERE id = ?",
                (self.outcome,),
            )
            worker = threading.Thread(target=promote)
            worker.start()
            try:
                self.assertTrue(started.wait(5))
                self.assertFalse(finished.wait(0.1))
            finally:
                conn.commit()
                worker.join(5)
        self.assertFalse(worker.is_alive())
        self.assertEqual(results[0].code, 'LESSON_SOURCE_INVALID')
        self.assertEqual(self.store.list_operational_lesson_decisions(self.lesson_id), [])

    def test_context_uses_one_snapshot_across_concurrent_correction(self):
        self.check(self.promote())
        original = self.store._active_lessons
        other = TaskStore(self.store.db_path)

        def correct_after_decisions(conn):
            records = original(conn)
            self.check(self.correct(other))
            return records

        with patch.object(self.store, '_active_lessons', correct_after_decisions):
            snapshot = self.project()
        self.assertEqual(len(snapshot['projected']), 1)
        self.assertEqual(self.project()['projected'], [])

    def test_existing_database_gets_source_index_without_losing_decisions(self):
        self.check(self.promote())
        history = self.store.list_operational_lesson_decisions(self.lesson_id)
        with closing(self.store._connect()) as conn:
            conn.execute('DROP INDEX idx_task_outcomes_supersedes')
        reopened = TaskStore(self.store.db_path)
        self.assertEqual(reopened.list_operational_lesson_decisions(self.lesson_id), history)
        with closing(reopened._connect()) as conn:
            names = [row['name'] for row in conn.execute("PRAGMA index_list(task_outcomes)")]
        self.assertIn('idx_task_outcomes_supersedes', names)

    def test_projection_queries_are_constant_across_backlog_and_supersession_is_indexed(self):
        self.check(self.promote())
        original = self.store._connect

        def count_projection():
            selects = []
            def traced():
                conn = original()
                conn.set_trace_callback(lambda sql: selects.append(sql) if sql.lstrip().upper().startswith('SELECT') else None)
                return conn
            with patch.object(self.store, '_connect', traced):
                projection = self.project()
            return len(selects), projection

        baseline, _ = count_projection()
        with closing(original()) as conn:
            for index in range(100):
                inserted = conn.execute('INSERT INTO task_outcomes(task_id, run_id, outcome_status, failure_class, escaped_defect, rework_count, operator_intervention_count, actor_id, actor_class, source, notes, task_revision, supersedes_outcome_id, created_at) SELECT task_id, run_id, outcome_status, failure_class, escaped_defect, rework_count, operator_intervention_count, actor_id, actor_class, source, notes, task_revision, NULL, created_at FROM task_outcomes WHERE id = ?', (self.outcome,))
                refs = [f'outcome:{inserted.lastrowid}' if ref.startswith('outcome:') else ref for ref in self.record['source_refs']]
                conn.execute('INSERT INTO operational_lessons SELECT ?, lesson_version, status, claim, source_kind, ?, applicability, created_by, created_at, promotion, retirement, superseded_by FROM operational_lessons WHERE lesson_id = ?', (f'BACKLOG-{index}', json.dumps(sorted(refs)), self.lesson_id))
                conn.execute('INSERT INTO operational_lesson_decisions(lesson_id, decision_kind, decision_payload, decided_by, decided_at, created_at) SELECT ?, decision_kind, decision_payload, decided_by, decided_at, created_at FROM operational_lesson_decisions WHERE lesson_id = ?', (f'BACKLOG-{index}', self.lesson_id))
            plan = conn.execute('EXPLAIN QUERY PLAN SELECT id FROM task_outcomes WHERE supersedes_outcome_id = ? LIMIT 1', (self.outcome,)).fetchall()
        count, projection = count_projection()
        self.assertEqual(baseline, 3)
        self.assertEqual(count, baseline)
        self.assertEqual(len(projection['projected']), 101)
        self.assertTrue(any('idx_task_outcomes_supersedes' in row['detail'] for row in plan))


if __name__ == '__main__':
    unittest.main()
