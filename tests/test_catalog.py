"""Positive and negative controls for the new independent verifiers."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    def check_case(self, case, fixture, filename, old, new, mutation):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / filename
            shutil.copyfile(ROOT / "evals/fixtures" / fixture / filename, target)
            original = target.read_text()
            self.assertIn(old, original)
            command = [sys.executable, "-B", str(ROOT / "evals/verify.py"), str(case), tmp]
            def run():
                return subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(run().returncode, 0, "Unmodified fixture must fail")
            correct = original.replace(old, new)
            target.write_text(correct)
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr)
            target.write_text(mutation(correct))
            self.assertNotEqual(run().returncode, 0, "Regression must fail")

    @unittest.skipUnless(os.environ.get("EVAL_VENDOR") and shutil.which("php"), "Requires Illuminate dependencies")
    def test_laravel(self):
        self.check_case(4, "laravel", "routes.php",
                        "return new ", "if ($request->query('status') !== null) {\n            $orders = $orders->where('status', $request->query('status'))->values();\n        }\n        return new ",
                        lambda text: text.replace("->where('owner_id', (int) $request->header('X-Test-Owner'))", ""))

    @unittest.skipUnless(os.environ.get("EVAL_TYPESCRIPT") == "1", "Requires Node 24")
    def test_typescript(self):
        self.check_case(5, "typescript", "validation.ts",
                        "email.includes('@')", "isValidEmail(email)",
                        lambda text: text.replace("return isValidEmail(email);", "return true;"))
