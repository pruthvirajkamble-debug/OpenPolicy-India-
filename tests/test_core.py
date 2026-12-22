import math
import tempfile
import unittest
from pathlib import Path

from openpolicy.core import weighted_scores, progress, score_files, monitor_file

ROOT = Path(__file__).resolve().parents[1]


class ScoreTests(unittest.TestCase):
    def test_example(self):
        results = score_files(ROOT / "data/criteria.csv", ROOT / "data/option_scores.csv")
        self.assertEqual([x["option"] for x in results], ["Community early warning", "Integrated approach", "Drainage upgrades"])
        self.assertEqual([x["score_out_of_5"] for x in results], [3.85, 3.8, 3.15])

    def test_normalisation_and_ties(self):
        r = weighted_scores({"a": 2, "b": 3}, {"Z": {"a": 3, "b": 3}, "A": {"a": 3, "b": 3}})
        self.assertEqual([(x["option"], x["rank"]) for x in r], [("A", 1), ("Z", 1)])
        self.assertEqual(r[0]["score_out_of_5"], 3)

    def test_invalid(self):
        for bad in (-1, 6, math.nan, math.inf):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                weighted_scores({"a": 1}, {"O": {"a": bad}})
        with self.assertRaises(ValueError):
            weighted_scores({"a": 0}, {"O": {"a": 1}})
        with self.assertRaises(ValueError):
            weighted_scores({"a": 1}, {"O": {"b": 1}})

    def test_duplicate_row_error(self):
        with tempfile.TemporaryDirectory() as td:
            scores = Path(td) / "scores.csv"
            scores.write_text("option,criterion,score\nO,Equity,3\nO,Equity,4\n")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                score_files(ROOT / "data/criteria.csv", scores)

    def test_header_error(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.csv"
            p.write_text("option,wrong,score\nA,a,3\n")
            with self.assertRaisesRegex(ValueError, "expected columns"):
                score_files(ROOT / "data/criteria.csv", p)


class MonitorTests(unittest.TestCase):
    def test_rising(self):
        self.assertEqual(progress(40, 90, 70), 60)
        self.assertEqual(progress(40, 90, 100), 120)
        self.assertEqual(progress(40, 90, 30), -20)

    def test_falling(self):
        self.assertEqual(progress(12, 4, 7), 62.5)
        self.assertEqual(progress(12, 4, 4), 100)

    def test_equal_target(self):
        self.assertIsNone(progress(5, 5, 7))

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            progress(0, 10, float("inf"))

    def test_example_file(self):
        rows = monitor_file(ROOT / "data/indicators.csv")
        self.assertEqual([r["progress_percent"] for r in rows], [60, 62.5, 60, None])
        self.assertEqual(rows[-1]["status"], "no change target")


if __name__ == "__main__":
    unittest.main()
