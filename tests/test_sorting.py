from unittest import TestCase

from fibonacci_lab.sorting import insertion_sort, merge_sort


class TestSorting(TestCase):
    def test_required_inputs(self) -> None:
        cases = [
            ([], []),
            ([7], [7]),
            ([1, 2, 3], [1, 2, 3]),
            ([3, 2, 1], [1, 2, 3]),
            ([2, 1, 2, 1], [1, 1, 2, 2]),
            ([-2, 4, -7, 0], [-7, -2, 0, 4]),
        ]
        for sort in (insertion_sort, merge_sort):
            for values, expected in cases:
                with self.subTest(algorithm=sort.__name__, values=values):
                    original = values.copy()
                    result = sort(values)
                    self.assertEqual(result, expected)
                    self.assertEqual(values, original)
                    self.assertIsNot(result, values)

    def test_invalid_type(self) -> None:
        for sort in (insertion_sort, merge_sort):
            for values in ((1, 2), [1, "2"], [1, 2.0], [1, True]):
                with self.subTest(algorithm=sort.__name__, values=values):
                    with self.assertRaises(TypeError):
                        sort(values)
