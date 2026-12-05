import subprocess
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
from diff_metrics import measure


class DiffMetricsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")
        (self.root / "orders.py").write_text("one\ntwo\n")
        (self.root / "old name.txt").write_text("rename me\n")
        (self.root / "delete.txt").write_text("delete me\n")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")
        self.baseline = self.git("rev-parse", "HEAD").decode().strip()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args])

    def metrics(self):
        return measure(self.root, self.baseline, {"orders.py"})[1]

    def test_zero_diff(self):
        self.assertEqual(self.metrics()["files"], 0)

    def test_combined_changes_without_mutation(self):
        (self.root / "orders.py").write_text("one\nthree\n")
        self.git("add", "orders.py")
        (self.root / "orders.py").write_text("one\nthree\nfour\n")
        (self.root / "old name.txt").rename(self.root / "new name.txt")
        (self.root / "delete.txt").unlink()
        (self.root / "package.json").write_text("{}\n")
        (self.root / "binary.dat").write_bytes(b"\x00\x01")
        before = self.git("status", "--porcelain=v1", "-z")
        index = (self.root / ".git/index").read_bytes()
        result = self.metrics()
        self.assertEqual(result["files"], 5)
        self.assertEqual(result["added_lines"], 3)
        self.assertEqual(result["removed_lines"], 2)
        self.assertEqual(result["binary_files"], ["binary.dat"])
        self.assertEqual(result["manifest_changes"], ["package.json"])
        self.assertEqual(result["out_of_scope"], ["binary.dat", "delete.txt", "new name.txt", "old name.txt", "package.json"])
        self.assertIn({"status": "R", "old_path": "old name.txt", "path": "new name.txt"}, result["changes"])
        self.assertEqual(before, self.git("status", "--porcelain=v1", "-z"))
        self.assertEqual(index, (self.root / ".git/index").read_bytes())

    def test_invalid_baseline(self):
        with self.assertRaises(subprocess.CalledProcessError):
            measure(self.root, "missing", [])
