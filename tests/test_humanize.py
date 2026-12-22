import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from humanize import drift, find, report

OLD = "Chair, Bangladesh will not accept delay. UNHCR needs 2 pledges."


class HumanizeTest(unittest.TestCase):
    def test_finds_line_numbers(self):
        hits = find("Who pays?\nLet me be clear: we act.")
        self.assertEqual((hits[0]["line"], hits[0]["rule"]), (2, "staged run-up"))

    def test_clean_text_scores_100(self):
        self.assertEqual(report("Who pays? The country next door.")["habit_score"], 100)

    def test_same_text_has_no_drift(self):
        self.assertEqual(drift(OLD, OLD), [])

    def test_reordering_is_allowed(self):
        self.assertEqual(drift(OLD, "UNHCR needs 2 pledges. Chair, Bangladesh will not accept delay."), [])

    def test_catches_lost_negation(self):
        self.assertIn("negations removed: not", drift(OLD, OLD.replace(" not", "")))

    def test_catches_changed_number(self):
        self.assertTrue(drift(OLD, OLD.replace("2 pledges", "3 pledges")))

    def test_catches_weakened_promise(self):
        self.assertTrue(drift(OLD, OLD.replace("will", "may")))

    def test_catches_lost_name(self):
        self.assertIn("names removed: Bangladesh", drift(OLD, OLD.replace("Bangladesh", "we")))


if __name__ == "__main__":
    unittest.main()
