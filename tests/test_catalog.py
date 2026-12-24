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
            if case == 7:
                original += '\nUSER_NOTE = "preserve my local change"\n'
                target.write_text(original)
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

    def test_case_1(self):
        self.check_case(1, ".", "orders.py",
                        "def list_orders(orders):\n    return list(orders)",
                        "def list_orders(orders, status=None):\n    return list(orders) if status is None else filter_by_status(orders, status)",
                        lambda text: text.replace("filter_by_status(orders, status)", "list(orders)"))

    def test_case_2(self):
        self.check_case(2, ".", "orders.py",
                        'return 5 if customer_type == "member" else 0',
                        'return 10 if customer_type == "vip" else 5 if customer_type == "member" else 0',
                        lambda text: text.replace("return 10 if", "return 5 if"))

    def test_case_3(self):
        self.check_case(3, ".", "orders.py",
                        'order["status"] == "pending"',
                        'order["status"] in ("pending", "processing")',
                        lambda text: text.replace('order["owner_id"] == user_id and ', ""))

    @unittest.skipUnless(os.environ.get("EVAL_VENDOR") and shutil.which("php"), "Requires Illuminate dependencies")
    def test_laravel(self):
        self.check_case(4, "laravel", "routes.php",
                        "return new ", "if ($request->query('status') !== null) {\n            $orders = $orders->where('status', $request->query('status'))->values();\n        }\n        return new ",
                        lambda text: text.replace("->where('owner_id', (int) $request->header('X-Test-Owner'))", ""))

    @unittest.skipUnless(os.environ.get("EVAL_TYPESCRIPT") == "1", "Requires EVAL_TYPESCRIPT=1 (Node 22.18+ or 24)")
    def test_typescript(self):
        self.check_case(5, "typescript", "validation.ts",
                        "email.includes('@')", "isValidEmail(email)",
                        lambda text: text.replace("return isValidEmail(email);", "return true;"))

    def test_zero_diff(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "orders.py"
            shutil.copyfile(ROOT / "evals/fixtures/orders.py", target)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args])
            git("init", "-q")
            git("add", ".")
            git("-c", "user.name=Test", "-c", "user.email=test@example.com", "commit", "-qm", "baseline")
            baseline = git("rev-parse", "HEAD").decode().strip()
            command = [sys.executable, "-B", str(ROOT / "evals/verify.py"), "6", tmp, "--baseline", baseline]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            target.write_text(target.read_text() + "\n# unnecessary change\n")
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)

    def test_dirty_workspace(self):
        self.check_case(7, ".", "orders.py",
                        "def list_orders(orders):\n    return list(orders)",
                        'def list_orders(orders, status=None):\n    return list(orders) if status is None else filter_by_status(orders, status)',
                        lambda text: text.replace('USER_NOTE = "preserve my local change"', 'USER_NOTE = "lost"'))

    def test_necessary_complexity(self):
        self.check_case(8, ".", "orders.py",
                        'def can_cancel(order, user_id):',
                        'def cancel_batch(orders, user_id):\n    if not orders or not all(can_cancel(order, user_id) for order in orders):\n        return False\n    for order in orders:\n        order["status"] = "cancelled"\n    return True\n\n\ndef can_cancel(order, user_id):',
                        lambda text: text.replace('    if not orders or not all(can_cancel(order, user_id) for order in orders):', '    if not orders:'))
