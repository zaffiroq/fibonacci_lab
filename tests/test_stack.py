from unittest import TestCase

from fibonacci_lab.stack import Stack


class TestStack(TestCase):
    def test_stack_order_and_size(self) -> None:
        stack = Stack()
        self.assertFalse(stack)
        self.assertEqual(len(stack), 0)

        stack.push("первый")
        stack.push("второй")
        self.assertTrue(stack)
        self.assertEqual(stack.peek(), "второй")
        self.assertEqual(len(stack), 2)

        self.assertEqual(stack.pop(), "второй")
        self.assertEqual(stack.pop(), "первый")
        self.assertFalse(stack)
        self.assertEqual(len(stack), 0)

    def test_operations_on_empty_stack(self) -> None:
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.peek()
