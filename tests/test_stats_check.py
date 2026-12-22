import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from stats_check import change, check

ROW = {"id": "D1", "claim": "c", "value": 121, "unit": "u", "place": "p", "year": 2025,
       "kind": "count", "tier": "primary", "sources": ["https://example.org"]}


class StatsTest(unittest.TestCase):
    def test_growth_maths(self):
        percent, annual = change(121, 2025, 100, 2023)
        self.assertAlmostEqual(percent, 21)
        self.assertAlmostEqual(annual, 10)

    def test_zero_base(self):
        self.assertEqual(change(5, 2025, 0, 2020), (None, None))

    def test_good_row(self):
        self.assertEqual(check([ROW], today=2026)[0], [])

    def test_weak_secondary_figure(self):
        self.assertTrue(check([{**ROW, "tier": "secondary"}], today=2026)[0])


if __name__ == "__main__":
    unittest.main()
