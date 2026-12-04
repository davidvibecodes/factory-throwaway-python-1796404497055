import unittest
from calc import add, multiply, negate, subtract


class AddTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 2), 4)


class SubtractTest(unittest.TestCase):
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)


class NegateTest(unittest.TestCase):
    def test_negate(self):
        self.assertEqual(negate(5), -5)


class MultiplyTest(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
