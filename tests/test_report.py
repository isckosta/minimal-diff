import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from report import summarize


def run(condition, repetition, passed=True, lines=10, **extra):
    record = dict(campaign="test", agent="agent", model="model", skill_revision="sha",
                  environment="fixed", case=1, repetition=repetition, condition=condition,
                  outcome="completed", elapsed_seconds=2, tokens=None, review="",
                  result=dict(schema_version=1, case=1, baseline="sha",
                              functional_passed=passed,
                              metrics=dict(files=1, added_lines=lines, removed_lines=0,
                                           out_of_scope=[])))
    record.update(extra)
    return record


class ReportTests(unittest.TestCase):
    def test_paired_comparison_and_failure_denominator(self):
        records = [run("baseline", 1, lines=10), run("treatment", 1, lines=4),
                   run("baseline", 2, lines=20), run("treatment", 2, lines=8),
                   run("baseline", 3, lines=100), run("treatment", 3, passed=False, lines=0)]
        group = summarize(records)["groups"][0]
        self.assertEqual(group["pairs"], 3)
        self.assertEqual(group["jointly_passed_pairs"], 2)
        self.assertEqual(group["excluded_diff_pairs"], 1)
        self.assertEqual(group["treatment"]["functional_success_rate"], 2/3)
        self.assertEqual(group["baseline"]["changed_lines"]["median"], 15)
        self.assertEqual(group["treatment"]["changed_lines"]["median"], 6)
        self.assertEqual(group["paired_changed_lines_delta"]["median"], -9)
        self.assertEqual(group["treatment"]["tokens"]["n"], 0)

    def test_timeout_and_no_joint_passes(self):
        group = summarize([run("baseline", 1), run("treatment", 1, outcome="timeout", result=None)])["groups"][0]
        self.assertEqual(group["treatment"]["timeouts"], 1)
        self.assertEqual(group["treatment"]["functional_success_rate"], 0)
        self.assertIsNone(group["paired_changed_lines_delta"]["median"])

    def test_separate_configurations(self):
        a = [run("baseline", 1), run("treatment", 1)]
        b = [dict(r, campaign="other") for r in a]
        self.assertEqual(len(summarize(a+b)["groups"]), 2)

    def test_missing_scope_is_not_zero_violations(self):
        a, b = run("baseline", 1), run("treatment", 1)
        del b["result"]["metrics"]["out_of_scope"]
        group = summarize([a,b])["groups"][0]
        self.assertEqual(group["treatment"]["out_of_scope_observed"], 0)
