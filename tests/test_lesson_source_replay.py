from contextlib import redirect_stdout
import importlib.util
from io import StringIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from runtime.state.lesson_source import CanonicalLessonSource


class LessonSourceReplayTests(unittest.TestCase):
    def test_replay_fails_when_production_admits_invalid_sources(self):
        path = Path(__file__).resolve().parents[1] / 'work/evals/lesson-source-freshness.py'
        spec = importlib.util.spec_from_file_location('lesson_source_replay', path)
        replay = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(replay)
        output = StringIO()
        with patch.object(CanonicalLessonSource, 'rejection', return_value=None):
            with patch('sys.argv', [str(path), 'dev']), redirect_stdout(output):
                result = replay.main()
        report = json.loads(output.getvalue())
        self.assertEqual(result, 1)
        self.assertEqual(report['production_correct'], 5)
        self.assertEqual(report['total'], 8)
        failures = [case['id'] for case in report['cases'] if case['production']['decision'] != case['expected']]
        self.assertEqual(failures, ['D05', 'D06', 'D08'])


if __name__ == '__main__':
    unittest.main()
