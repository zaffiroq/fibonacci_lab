from unittest import TestCase

from fibonacci_lab.fibonacci import fibonacci_iterative, fibonacci_recursive


class TestFibonacci(TestCase):
    def test_known_values(self) -> None:
        expected = [(0, 0), (1, 1), (2, 1), (6, 8), (10, 55), (20, 6765)]
        for fibonacci in (fibonacci_iterative, fibonacci_recursive):
            for index, value in expected:
                with self.subTest(function=fibonacci.__name__, index=index):
                    self.assertEqual(fibonacci(index), value)

    def test_negative_index(self) -> None:
        for fibonacci in (fibonacci_iterative, fibonacci_recursive):
            with self.subTest(function=fibonacci.__name__):
                with self.assertRaises(ValueError):
                    fibonacci(-1)

    def test_invalid_type(self) -> None:
        for fibonacci in (fibonacci_iterative, fibonacci_recursive):
            for value in ("5", 5.0, True):
                with self.subTest(function=fibonacci.__name__, value=value):
                    with self.assertRaises(TypeError):
                        fibonacci(value)
