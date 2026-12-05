"""Independent functional checks for the orders fixture (run in an isolated environment)."""
import argparse
import importlib.util
import unittest
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("case", type=int, choices=(0, 1, 2, 3),
                    help="0 = baseline; 1-3 = eval ID")
parser.add_argument("workspace", type=Path)
args = parser.parse_args()

spec = importlib.util.spec_from_file_location("orders", args.workspace / "orders.py")
orders = importlib.util.module_from_spec(spec)
spec.loader.exec_module(orders)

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

    def test_case_3(self):
        processing = {"id": 4, "status": "processing", "owner_id": 7}
        self.assertTrue(orders.can_cancel(processing, 7))
        self.assertFalse(orders.can_cancel(processing, 8))
        self.assertFalse(orders.can_cancel({"status": "cancelled", "owner_id": 7}, 7))


suite = unittest.defaultTestLoader.loadTestsFromTestCase(BaselineTests)
if args.case:
    suite.addTest(FeatureTests(f"test_case_{args.case}"))
raise SystemExit(0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1)
