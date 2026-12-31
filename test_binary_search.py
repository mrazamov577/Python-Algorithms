"""Run with python -m unittest -v test_binary_search."""

import unittest
from itertools import combinations_with_replacement

from binary_search import binary_search, count_occurrences, search_range


class BinarySearchTests(unittest.TestCase):
    def check_results(self, values, target):
        numbers = list(values)
        hits = [i for i, value in enumerate(values) if value == target]
        bounds = (hits[0], hits[-1]) if hits else (-1, -1)
        self.assertEqual(binary_search(numbers, target), bounds[0])
        self.assertEqual(search_range(numbers, target), bounds)
        self.assertEqual(count_occurrences(numbers, target), len(hits))
        self.assertEqual(tuple(numbers), values)

    def test_all_small_sorted_inputs(self):
        for size in range(9):
            for values in combinations_with_replacement(range(-2, 3), size):
                for target in range(-3, 4):
                    with self.subTest(values=values, target=target):
                        self.check_results(values, target)

    def test_large_integers_and_long_run(self):
        limit = 10**100
        values = (-limit,) + (0,) * 4096 + (limit,)
        for target in (-limit, -1, 0, 1, limit):
            with self.subTest(target=target):
                self.check_results(values, target)


if __name__ == "__main__":
    unittest.main()
