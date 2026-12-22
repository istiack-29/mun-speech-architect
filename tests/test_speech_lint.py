import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from speech_lint import analyse


class LintTest(unittest.TestCase):
    def test_flags_english_stock_phrases(self):
        report = analyse("In today\u2019s interconnected world, we must delve deeper.")
        self.assertEqual(len(report["warnings"]), 2)

    def test_flags_bangla_stock_phrase(self):
        self.assertTrue(analyse("বর্তমান বিশ্বে শরণার্থী সংকট বড় সমস্যা।")["warnings"])

    def test_flags_over_time(self):
        self.assertIn("over time", analyse("word " * 20 + ".", seconds=5)["warnings"][0])

    def test_plain_speech_passes(self):
        self.assertEqual(analyse("Who pays? The country next door.")["warnings"], [])


if __name__ == "__main__":
    unittest.main()
