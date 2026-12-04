import runpy
import unittest
from pathlib import Path


dot_product = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "dot-product" / "dot-product.py")
)["dot_product"]


class DotProductTests(unittest.TestCase):
    def test_equal_length_returns_float(self):
        result = dot_product([1.5, -2, 3], [2, 3, 0])
        self.assertEqual(result, -3.0)
        self.assertIsInstance(result, float)

    def test_empty_vectors_return_zero(self):
        result = dot_product([], [])
        self.assertEqual(result, 0.0)
        self.assertIsInstance(result, float)

    def test_rejects_mismatched_lengths_in_both_orders(self):
        for x, y in (([1], [2, 3]), ([1, 2], [3]), ([], [1]), ([1], [])):
            with self.subTest(x=x, y=y):
                with self.assertRaises(ValueError):
                    dot_product(x, y)
