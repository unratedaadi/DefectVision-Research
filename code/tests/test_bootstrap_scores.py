import unittest

from scripts.bootstrap_scores import auc, percentile


class BootstrapScoreTests(unittest.TestCase):
    def test_auc_ranking_and_ties(self) -> None:
        self.assertEqual(auc([2.0], [1.0]), 1.0)
        self.assertEqual(auc([1.0], [2.0]), 0.0)
        self.assertEqual(auc([1.0], [1.0]), 0.5)

    def test_percentile_interpolation(self) -> None:
        self.assertEqual(percentile([0.0, 1.0], .25), .25)


if __name__ == "__main__":
    unittest.main()
