"""Compare merge sort with Python's sorted and check search integration."""

import unittest
from itertools import product

from binary_search import count_occurrences, search_range
from merge_sort import merge_sort


class MergeSortTests(unittest.TestCase):
    def test_small_inputs(self):
        for size in range(8):
            for values in product((-1, 0, 1), repeat=size):
                with self.subTest(values=values):
                    numbers = list(values)
                    result = merge_sort(numbers)
                    self.assertEqual(result, sorted(values))
                    self.assertIsNot(result, numbers)
                    self.assertEqual(tuple(numbers), values)

    def test_equal_values_keep_their_order(self):
        class TaggedInt(int):
            pass

        first, second = TaggedInt(3), TaggedInt(3)
        result = merge_sort([first, 5, 1, second])
        self.assertIs(result[1], first)
        self.assertIs(result[2], second)

    def test_descending_odd_length(self):
        self.assertEqual(merge_sort(list(range(4096, -1, -1))), list(range(4097)))

    def test_search_after_sorting(self):
        ordered = merge_sort([8, 3, -1, 3])
        self.assertEqual(search_range(ordered, 3), (1, 2))
        self.assertEqual(count_occurrences(ordered, 3), 2)
        self.assertEqual(search_range(ordered, 5), (-1, -1))


if __name__ == "__main__":
    unittest.main()
