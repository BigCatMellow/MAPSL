import contextlib
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_dispatch_freshness", ROOT / "scripts" / "check_dispatch_freshness.py"
)
assert SPEC is not None and SPEC.loader is not None
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class DispatchFreshnessTests(unittest.TestCase):
    def run_check(self, args, text=None):
        with tempfile.TemporaryDirectory() as directory:
            checklist = Path(directory) / "CAPABILITY_CHECKLIST.md"
            if text is not None:
                checklist.write_text(text, encoding="utf-8")
            with patch.object(CHECK, "CHECKLIST", checklist), patch.object(
                sys, "argv", ["check_dispatch_freshness.py", *args]
            ), contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
                code = CHECK.main()
            return code, out.getvalue(), err.getvalue()

    def test_linked_successor_row_and_distinct_status_columns(self):
        row = "| [6.22](https://example.invalid/old#L20) | Context | DONE | VERIFY | Updated 2026-11-29 | Next |"
        code, out, err = self.run_check(["6.22", "--cited-note", "2026-11-01-old.md"], row)
        self.assertEqual(code, 1)
        self.assertIn("source status: DONE; successor evidence: VERIFY", out)
        self.assertIn("WARNING", err)

    def test_plain_legacy_row_still_works(self):
        row = "| 6.22 | Context | IN PROGRESS | Updated 2026-11-29 |"
        self.assertEqual(self.run_check(["6.22", "--cited-note", "2026-12-01-new.md"], row)[0], 0)

    def test_missing_row_or_checklist_is_unknown(self):
        for text in ("| 6.23 | Other | DONE |", None):
            with self.subTest(text=text):
                self.assertEqual(self.run_check(["6.22"], text)[0], 1)

    def test_missing_date_does_not_claim_freshness(self):
        row = "| [6.22](https://example.invalid) | Context | DONE | VERIFY | Proof | Next |"
        self.assertEqual(self.run_check(["6.22", "--cited-note", "2026-12-01-new.md"], row)[0], 1)
        self.assertEqual(self.run_check(["6.22", "--cited-note", "undated.md"], row)[0], 1)

    def test_actual_successor_rows_are_retrievable(self):
        text = (ROOT / "work" / "roadmaps" / "CAPABILITY_CHECKLIST.md").read_text()
        for row_id in ("6.22", "6.21", "H1", "D2a"):
            with self.subTest(row=row_id):
                self.assertIsNotNone(CHECK.find_row_cell(text, row_id))

    def test_observed_stale_report_is_rejected(self):
        expected = "3bd713dec7aef004858b553d3b7b2a6e6faa051f"
        returned = "54d80f917f81f61e36bf01ed9e4ffb76dcf55d1f"
        code, _, err = self.run_check(["--expected-revision", expected, "--returned-revision", returned])
        self.assertEqual(code, 1)
        self.assertIn("STALE_OR_UNKNOWN_SUBJECT", err)

    def test_exact_subject_matches_without_approval_claim(self):
        subject = "3bd713dec7aef004858b553d3b7b2a6e6faa051f"
        code, out, _ = self.run_check(["--expected-revision", subject, "--returned-revision", subject])
        self.assertEqual(code, 0)
        self.assertIn("review other criteria separately", out)

    def test_invalid_and_missing_subjects_fail_closed(self):
        for subject in ("", "3bd713d", "z" * 40, "main"):
            with self.subTest(subject=subject):
                self.assertEqual(self.run_check(["--expected-revision", subject, "--returned-revision", subject])[0], 1)
        self.assertEqual(self.run_check(["--expected-revision", "a" * 40])[0], 1)


if __name__ == "__main__":
    unittest.main()
