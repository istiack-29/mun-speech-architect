import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from build_pdf import to_html
from score_gate import WEIGHTS, gate, should_stop


def reports(score=9, **override):
    result = {n: {"score": score, "critical": [], "objections": []} for n in WEIGHTS}
    result.update(override)
    return result


class GateTest(unittest.TestCase):
    def test_nine_passes(self):
        self.assertTrue(gate(reports())["passed"])

    def test_below_nine_fails(self):
        self.assertFalse(gate(reports(8.9))["passed"])

    def test_one_weak_area_fails(self):
        self.assertFalse(gate(reports(10, procedure={"score": 7, "critical": [], "objections": []}))["passed"])

    def test_critical_fails(self):
        self.assertFalse(gate(reports(10, evidence={"score": 10, "critical": ["fake number"], "objections": []}))["passed"])

    def test_missing_judge_is_error(self):
        data = reports()
        del data["oratory"]
        with self.assertRaises(ValueError):
            gate(data)

    def test_pdf_html_is_escaped(self):
        self.assertIn("&lt;script&gt;", to_html("<script>"))

    def test_stale_scores_are_rejected(self):
        with self.assertRaises(ValueError):
            gate(reports(), sha="abc")

    def test_stops_at_limit_or_stall(self):
        self.assertTrue(should_stop([1, 2, 3, 4, 5, 6, 7, 8]))
        self.assertTrue(should_stop([8, 8, 7.9]))
        self.assertFalse(should_stop([7, 8, 8.5]))

    def test_pdf_links_and_numbers(self):
        page = to_html("1. [UN](https://un.org/a)\n2. https://un.org/b.")
        self.assertIn("<ol>", page)
        self.assertEqual(page.count("<a href="), 2)

    def test_open_objection_blocks_a_ten(self):
        bad = {"score": 10, "critical": [], "objections": [{"id": "O1", "issue": "weak end", "status": "open"}]}
        self.assertFalse(gate(reports(10, oratory=bad))["passed"])


if __name__ == "__main__":
    unittest.main()
