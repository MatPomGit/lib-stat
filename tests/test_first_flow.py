import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from lib_stat import summarize_replicates


class FirstFlowTests(unittest.TestCase):
    def test_valid_failed_and_missing(self):
        result = summarize_replicates([1, None, 2, 3], experiment="trial", seed=41, expected=5)
        self.assertEqual(result, dict(experiment="trial", seed=41, expected=5,
            observed=4, valid=3, failed=1, missing=1, mean=2.0, sample_sd=1.0))

    def test_no_variance_from_single_observation(self):
        result = summarize_replicates([1], experiment="trial", seed=0, expected=1)
        self.assertIsNone(result["sample_sd"])
        result = summarize_replicates([], experiment="trial", seed=0, expected=1)
        self.assertIsNone(result["mean"])

    def test_adjacent_large_integers_keep_nonzero_sample_sd(self):
        low = 2 ** 53
        result = summarize_replicates([low, low + 1], experiment="trial", seed=0, expected=2)
        self.assertAlmostEqual(result["sample_sd"], 0.7071067811865476)
        self.assertIsInstance(result["mean"], float)

    def test_numeric_range_remains_bounded(self):
        for values in ([10 ** 400], [-1.7e308, 1.7e308]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                summarize_replicates(values, experiment="trial", seed=0, expected=2)

    def test_nonfinite_and_overfull(self):
        for values in ([1, 2], [float("inf")], [True]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                summarize_replicates(values, experiment="trial", seed=0, expected=1)
