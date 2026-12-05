import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from validate_runs import validate


class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.a = dict(campaign="test", skill_revision="abc", agent="test-agent",
                      model="model-1", environment="fixed", case=1, repetition=1,
                      condition="baseline", outcome="completed", elapsed_seconds=1,
                      tokens=None, review="", result=dict(schema_version=1, case=1,
                      baseline="def", functional_passed=False,
                      metrics=dict(files=1, added_lines=2, removed_lines=0)))
        self.b = copy.deepcopy(self.a)
        self.b["condition"] = "treatment"

    def test_pair_includes_functional_failure(self):
        self.assertEqual(len(validate([self.a, self.b])), 1)

    def test_timeout(self):
        self.b.update(outcome="timeout", result=None)
        self.assertEqual(len(validate([self.a, self.b])), 1)

    def test_incomplete_duplicate_and_mismatch(self):
        for records in ([self.a], [self.a, self.a, self.b],
                        [self.a, dict(self.b, model="different")]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                validate(records)

    def test_invalid_metrics(self):
        self.b["result"]["metrics"]["files"] = -1
        with self.assertRaises(ValueError):
            validate([self.a, self.b])
