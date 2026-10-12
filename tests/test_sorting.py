import unittest
from algorithms_and_toml.sorting import bubble_sort, insertion_sort, quick_sort


class SortingTests(unittest.TestCase):
    def test_bubble_sort_cases(self):
        self.check_sort(bubble_sort)

    def test_quick_sort_cases(self):
        self.check_sort(quick_sort)

    def test_insertion_sort_cases(self):
        self.check_sort(insertion_sort)

    def test_insertion_sort_sorted_input(self):
        values = [1, 2, 3, 4, 5]
        result = insertion_sort(values)
        self.assertEqual(result, values)
        self.assertIsNot(result, values)

    def test_insertion_sort_key_and_stability(self):
        values = [("first", 2), ("second", 1), ("third", 2), ("fourth", 1)]
        original = values.copy()
        self.assertEqual(
            insertion_sort(values, key=lambda item: item[1]),
            [("second", 1), ("fourth", 1), ("first", 2), ("third", 2)],
        )
        self.assertEqual(values, original)

    def test_insertion_sort_tuple(self):
        self.assertEqual(insertion_sort(("c", "a", "b")), ["a", "b", "c"])

    def check_sort(self, sort):
        for values, expected in [([], []), ([1], [1]), ([3, -1, 2, 2], [-1, 2, 2, 3]), ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5])]:
            with self.subTest(values=values):
                original = values.copy()
                self.assertEqual(sort(values), expected)
                self.assertEqual(values, original)

    def test_sort_with_key(self):
        values = [("b", 2), ("a", 3), ("c", 1)]
        self.assertEqual(quick_sort(values, key=lambda item: item[1]), [("c", 1), ("b", 2), ("a", 3)])
