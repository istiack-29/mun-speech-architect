import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from build_pdf import to_html
from score_gate import WEIGHTS, gate


def reports(score=9, **override):
    result = {n: {"score": score, "critical": []} for n in WEIGHTS}
    result.update(override)
    return result


class GateTest(unittest.TestCase):
    def test_nine_passes(self):
        self.assertTrue(gate(reports())["passed"])

    def test_below_nine_fails(self):
        self.assertFalse(gate(reports(8.9))["passed"])

    def test_one_weak_area_fails(self):
        self.assertFalse(gate(reports(10, procedure={"score": 7, "critical": []}))["passed"])

    def test_critical_fails(self):
        self.assertFalse(gate(reports(10, evidence={"score": 10, "critical": ["fake number"]}))["passed"])

    def test_missing_judge_is_error(self):
        data = reports()
        del data["oratory"]
        with self.assertRaises(ValueError):
            gate(data)

    def test_pdf_html_is_escaped(self):
        self.assertIn("&lt;script&gt;", to_html("<script>"))


if __name__ == "__main__":
    unittest.main()
