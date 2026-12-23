import unittest
import math
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(self.calc.subtrack(5, 3), 2)

    def test_multipy(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

    def test_power(self):
        self.assertEqual(self.calc.power(2, 3), 8)

    def test_sqrt(self):
        self.assertEqual(self.calc.sqrt(16), 4)
        with self.assertRaises(ValueError):
            self.calc.sqrt(-9)

    def test_factorial(self):
        self.assertEqual(self.calc.factorial(5), 120)
        with self.assertRaises(ValueError):
            self.calc.factorial(-3)

    def test_sin(self):
        self.assertAlmostEqual(self.calc.sin(math.pi / 2), 1.0)

    def test_cos(self):
        self.assertAlmostEqual(self.calc.cos(0), 1.0)