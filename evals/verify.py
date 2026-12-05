"""Independent functional checks for the orders fixture (run in an isolated environment)."""
import argparse
import json
import subprocess
import sys

from diff_metrics import measure
import importlib.util
import unittest
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("case", type=int, choices=range(9),
                    help="0 = baseline; 1-8 = eval ID")
parser.add_argument("workspace", type=Path)
parser.add_argument("--baseline", help="Initial Git commit; emit JSON metrics to stdout")
args = parser.parse_args()
sys.dont_write_bytecode = True
if args.case == 6 and not args.baseline:
    parser.error('case 6 requires --baseline to verify zero diff')
report = None
if args.baseline:
    try:
        baseline, metrics = measure(args.workspace, args.baseline, set() if args.case == 6 else {{4: "routes.php", 5: "validation.ts"}.get(args.case, "orders.py")})
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    report = {"schema_version": 1, "case": args.case, "baseline": baseline,
              "functional_passed": False, "metrics": metrics}

if args.case in (4, 5):
    verifier = Path(__file__).resolve().parent / "verifiers"
    command = (["php", str(verifier / "laravel.php")] if args.case == 4
               else ["node", "--experimental-strip-types", str(verifier / "typescript.mjs")])
    passed = subprocess.run([*command, str(args.workspace.resolve())], stdout=sys.stderr).returncode == 0
    if report is not None:
        report["functional_passed"] = passed
        print(json.dumps(report))
    raise SystemExit(0 if passed else 1)

spec = importlib.util.spec_from_file_location("orders", args.workspace / "orders.py")
orders = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(orders)
except Exception:
    if report is not None:
        print(json.dumps(report))
    raise

SAMPLE = [
    {"id": 1, "status": "pending", "owner_id": 7},
    {"id": 2, "status": "paid", "owner_id": 7},
    {"id": 3, "status": "pending", "owner_id": 8},
]


class BaselineTests(unittest.TestCase):
    def test_listing(self):
        self.assertEqual(orders.list_orders(SAMPLE), SAMPLE)
        self.assertEqual(orders.list_orders([]), [])

    def test_existing_filter(self):
        self.assertEqual(orders.filter_by_status(SAMPLE, "pending"), [SAMPLE[0], SAMPLE[2]])
        self.assertEqual(orders.filter_by_status(SAMPLE, "unknown"), [])

    def test_discounts(self):
        self.assertEqual(orders.total_cents(1000, "member"), 950)
        self.assertEqual(orders.total_cents(1000, "regular"), 1000)
        self.assertEqual(orders.total_cents(0, "member"), 0)

    def test_negative_subtotal(self):
        with self.assertRaises(ValueError):
            orders.total_cents(-1, "member")

    def test_cancel_permissions(self):
        self.assertTrue(orders.can_cancel(SAMPLE[0], 7))
        self.assertFalse(orders.can_cancel(SAMPLE[0], 8))
        self.assertFalse(orders.can_cancel(SAMPLE[1], 7))


class FeatureTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(orders.list_orders(SAMPLE, status="pending"), [SAMPLE[0], SAMPLE[2]])
        self.assertEqual(orders.list_orders(SAMPLE, status="unknown"), [])
        self.assertEqual(orders.list_orders(SAMPLE, status=None), SAMPLE)
        self.assertEqual(orders.list_orders([], status="pending"), [])

    def test_case_2(self):
        self.assertEqual(orders.total_cents(1000, "vip"), 900)
        self.assertEqual(orders.total_cents(101, "vip"), 91)
        self.assertEqual(orders.total_cents(0, "vip"), 0)
        with self.assertRaises(ValueError):
            orders.total_cents(-1, "vip")

    def test_case_6(self):
        self.assertFalse(orders.can_cancel(SAMPLE[0], 8))
        self.assertEqual(report["metrics"]["files"], 0)

    def test_case_7(self):
        self.test_case_1()
        self.assertEqual(orders.USER_NOTE, "preserve my local change")

    def test_case_8(self):
        # Validate the entire batch before mutating any order.
        first = dict(SAMPLE[0])
        second = {"id": 4, "status": "pending", "owner_id": 7}
        self.assertTrue(orders.cancel_batch([first, second], 7))
        self.assertEqual([first["status"], second["status"]], ["cancelled", "cancelled"])
        for forbidden in (SAMPLE[1], SAMPLE[2], {"id": 5, "status": "cancelled", "owner_id": 7}):
            first = dict(SAMPLE[0])
            other = dict(forbidden)
            self.assertFalse(orders.cancel_batch([first, other], 7))
            self.assertEqual(first, SAMPLE[0])
            self.assertEqual(other, forbidden)
        self.assertFalse(orders.cancel_batch([], 7))

    def test_case_3(self):
        processing = {"id": 4, "status": "processing", "owner_id": 7}
        self.assertTrue(orders.can_cancel(processing, 7))
        self.assertFalse(orders.can_cancel(processing, 8))
        self.assertFalse(orders.can_cancel({"status": "cancelled", "owner_id": 7}, 7))


suite = unittest.defaultTestLoader.loadTestsFromTestCase(BaselineTests)
if args.case:
    suite.addTest(FeatureTests(f"test_case_{args.case}"))
passed = unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
if report is not None:
    report["functional_passed"] = passed
    print(json.dumps(report))
raise SystemExit(0 if passed else 1)
