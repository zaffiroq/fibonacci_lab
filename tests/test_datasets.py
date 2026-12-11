from unittest import TestCase

from fibonacci_lab.datasets import (
    duplicate_values,
    nearly_sorted_values,
    random_values,
    reversed_values,
    sorted_values,
)

GENERATORS = (
    random_values,
    sorted_values,
    reversed_values,
    nearly_sorted_values,
    duplicate_values,
)


class TestDatasets(TestCase):
    def test_empty_and_single_element(self) -> None:
        for generate in GENERATORS:
            with self.subTest(generator=generate.__name__):
                self.assertEqual(generate(0), [])
                self.assertEqual(len(generate(1)), 1)

    def test_same_seed_repeats_result(self) -> None:
        for generate in (random_values, nearly_sorted_values, duplicate_values):
            with self.subTest(generator=generate.__name__):
                self.assertEqual(generate(100, seed=42), generate(100, seed=42))

    def test_dataset_shapes(self) -> None:
        self.assertEqual(sorted_values(4), [0, 1, 2, 3])
        self.assertEqual(reversed_values(4), [3, 2, 1, 0])

        values = nearly_sorted_values(100, seed=42)
        changed = [index for index, value in enumerate(values) if index != value]
        self.assertEqual(len(values), 100)
        self.assertEqual(set(values), set(range(100)))
        self.assertEqual(len(changed), 2)
        self.assertEqual(changed[1] - changed[0], 1)

        duplicates = duplicate_values(100, seed=42)
        self.assertEqual(len(duplicates), 100)
        self.assertLessEqual(len(set(duplicates)), 5)

    def test_invalid_size(self) -> None:
        for generate in GENERATORS:
            with self.subTest(generator=generate.__name__):
                with self.assertRaises(ValueError):
                    generate(-1)
                with self.assertRaises(TypeError):
                    generate("10")
