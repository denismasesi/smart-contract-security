"""Check local accounting and clock rules with the Python standard library."""
import csv
import runpy
import unittest
from pathlib import Path

LABS = Path(__file__).resolve().parents[1] / "labs"
SHARE = LABS / "share-rounding"
TIME = LABS / "price-freshness"
redeem = runpy.run_path(str(SHARE / "run.py"))["redeem"]
classify = runpy.run_path(str(TIME / "run.py"))["classify"]


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class Accounting(unittest.TestCase):
    def test_ten_units(self):
        self.assertEqual(list(redeem(10, 3)), [(1, 10, 3, 3, 7), (2, 7, 2, 3, 4),
                                               (3, 4, 1, 4, 0)])

    def test_conservation_and_distribution(self):
        for units in range(101):
            for n in range(1, 21):
                rows = list(redeem(units, n))
                base, extra = divmod(units, n)
                expected = [base] * (n - extra) + [base + 1] * extra
                self.assertEqual([row[3] for row in rows], expected)
                total = 0
                for turn, before, count, paid, left in rows:
                    self.assertEqual(count, n - turn + 1)
                    self.assertEqual(total + before, units)
                    total += paid
                    self.assertEqual(total + left, units)
                self.assertEqual(total, units)

    def test_zero_payment_and_precision(self):
        self.assertEqual([r[3] for r in redeem(2, 3)], [0, 1, 1])
        self.assertEqual([r[3] for r in redeem(1000, 3)], [333, 333, 334])

    def test_invalid_inputs(self):
        for units, count in ((-1, 2), (10, 0), (3.5, 2), (4, True)):
            with self.assertRaises(ValueError):
                list(redeem(units, count))

    def test_table(self):
        rows = read_rows(SHARE / "results" / "payouts.csv")
        expected = [(u, *r) for u in range(9, 13) for r in redeem(u, 3)]
        self.assertEqual([tuple(map(int, r.values())) for r in rows], expected)


class Clock(unittest.TestCase):
    def test_inclusive_boundary(self):
        for age, decision in ((59, "within limit"), (60, "within limit"), (61, "too old")):
            self.assertEqual(classify(1000, 1000 - age, 60), decision)

    def test_missing_and_future(self):
        for t in (None, 0):
            self.assertEqual(classify(1000, t, 60), "missing")
        self.assertEqual(classify(1000, 1001, 60), "future")

    def test_zero_limit(self):
        self.assertEqual(classify(1000, 1000, 0), "within limit")
        self.assertEqual(classify(1000, 999, 0), "too old")

    def test_elapsed_time(self):
        for limit in range(101):
            decisions = [classify(100 + age, 100, limit) for age in range(105)]
            self.assertEqual(decisions, ["within limit"] * (limit + 1) + ["too old"] * (104 - limit))

    def test_invalid_inputs(self):
        for params in ((-1, None, 1), (1, -1, 3), (4, 0, -1), (4, False, 1)):
            with self.assertRaises(ValueError):
                classify(*params)

    def test_table(self):
        rows = read_rows(TIME / "results" / "decisions.csv")
        self.assertEqual([r["age_s"] for r in rows], ["", "", "0", "59", "60", "61"])
        for r in rows:
            updated = int(r["updated_s"]) if r["updated_s"] else None
            self.assertEqual(classify(int(r["clock_s"]), updated, int(r["limit_s"])), r["decision"])
