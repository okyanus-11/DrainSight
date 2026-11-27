import argparse
import unittest

from src.predict import confidence_value, positive_int, top_class_predictions


class ArgumentTypeTests(unittest.TestCase):
    def test_positive_int_accepts_positive_value(self):
        self.assertEqual(positive_int("4"), 4)

    def test_positive_int_rejects_zero(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            positive_int("0")

    def test_confidence_accepts_boundaries(self):
        self.assertEqual(confidence_value("0"), 0.0)
        self.assertEqual(confidence_value("1"), 1.0)

    def test_confidence_rejects_out_of_range_value(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            confidence_value("1.1")


class PredictionRankingTests(unittest.TestCase):
    def test_returns_highest_scores_first(self):
        predictions = top_class_predictions(
            [0.15, 0.70, 0.15],
            {0: "Open", 1: "Leaf-clogged", 2: "Underwater"},
            2,
        )
        self.assertEqual(
            predictions,
            [("Leaf-clogged", 0.70), ("Open", 0.15)],
        )

    def test_top_k_larger_than_class_count_is_safe(self):
        predictions = top_class_predictions(
            [0.2, 0.8],
            {0: "Open", 1: "Underwater"},
            5,
        )
        self.assertEqual(len(predictions), 2)
