import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from run_codex import git, prepare, schedule, usage


class CodexRunnerTests(unittest.TestCase):
    def test_schedule(self):
        plan = list(schedule(3))
        self.assertEqual(len(plan), 18)
        self.assertEqual(len(set(plan)), 18)
        self.assertEqual(plan[:4], [(1, 1, "baseline"), (1, 1, "treatment"),
                                    (1, 2, "treatment"), (1, 2, "baseline")])

    def test_workspace_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            for path, condition in ((a, "baseline"), (b, "treatment")):
                self.assertEqual(prepare(path, 1, condition), git(path, "rev-parse", "HEAD"))
                self.assertEqual(git(path, "status", "--porcelain"), "")
            self.assertFalse((a / ".agents").exists())
            self.assertTrue((b / ".agents/skills/minimal-diff/SKILL.md").is_file())
            self.assertEqual((a / "orders.py").read_bytes(), (b / "orders.py").read_bytes())

    def test_usage(self):
        self.assertIsNone(usage("invalid"))
        self.assertEqual(usage('{"type":"turn.completed","usage":{"input_tokens":10,"output_tokens":3}}'), 13)
