"""Unit tests for calculator operations module."""

import unittest
import math
from calculator.operations import (
    add,
    subtract,
    multiply,
    divide,
    modulo,
    square,
    square_root,
    cube,
)


class TestBasicOperations(unittest.TestCase):
    """Test cases for basic arithmetic operations."""

    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(10, 20), 30)

    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        self.assertEqual(add(-5, -3), -8)
        self.assertEqual(add(-10, 5), -5)

    def test_add_floats(self):
        """Test addition of floating point numbers."""
        self.assertAlmostEqual(add(2.5, 1.5), 4.0)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(20, 15), 5)

    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers."""
        self.assertEqual(subtract(-5, -3), -2)
        self.assertEqual(subtract(5, -3), 8)

    def test_subtract_floats(self):
        """Test subtraction of floating point numbers."""
        self.assertAlmostEqual(subtract(5.5, 2.3), 3.2)

    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        self.assertEqual(multiply(4, 5), 20)
        self.assertEqual(multiply(3, 7), 21)

    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        self.assertEqual(multiply(-4, 5), -20)
        self.assertEqual(multiply(-3, -7), 21)

    def test_multiply_floats(self):
        """Test multiplication of floating point numbers."""
        self.assertAlmostEqual(multiply(2.5, 4), 10.0)

    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 10), 0)

    def test_divide_positive_numbers(self):
        """Test division of positive numbers."""
        self.assertEqual(divide(10, 2), 5.0)
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        self.assertEqual(divide(-10, 2), -5.0)
        self.assertEqual(divide(-10, -2), 5.0)

    def test_divide_by_zero(self):
        """Test division by zero raises ValueError."""
        with self.assertRaises(ValueError) as context:
            divide(10, 0)
        self.assertIn("Cannot divide by zero", str(context.exception))


class TestAdvancedOperations(unittest.TestCase):
    """Test cases for advanced mathematical operations."""

    def test_modulo_positive_numbers(self):
        """Test modulo operation with positive numbers."""
        self.assertEqual(modulo(10, 3), 1)
        self.assertEqual(modulo(17, 5), 2)
        self.assertEqual(modulo(20, 4), 0)

    def test_modulo_negative_numbers(self):
        """Test modulo operation with negative numbers."""
        self.assertEqual(modulo(-10, 3), 2)
        self.assertEqual(modulo(10, -3), -2)

    def test_modulo_by_zero(self):
        """Test modulo by zero raises ValueError."""
        with self.assertRaises(ValueError) as context:
            modulo(10, 0)
        self.assertIn("Cannot calculate modulo with zero divisor", str(context.exception))

    def test_square_positive_numbers(self):
        """Test square operation with positive numbers."""
        self.assertEqual(square(5), 25)
        self.assertEqual(square(10), 100)
        self.assertAlmostEqual(square(3.5), 12.25)

    def test_square_negative_numbers(self):
        """Test square operation with negative numbers."""
        self.assertEqual(square(-5), 25)
        self.assertEqual(square(-3), 9)

    def test_square_zero(self):
        """Test square of zero."""
        self.assertEqual(square(0), 0)

    def test_square_root_positive_numbers(self):
        """Test square root of positive numbers."""
        self.assertEqual(square_root(25), 5.0)
        self.assertEqual(square_root(4), 2.0)
        self.assertAlmostEqual(square_root(2), math.sqrt(2))

    def test_square_root_zero(self):
        """Test square root of zero."""
        self.assertEqual(square_root(0), 0.0)

    def test_square_root_negative_number(self):
        """Test square root of negative number raises ValueError."""
        with self.assertRaises(ValueError) as context:
            square_root(-1)
        self.assertIn("Cannot calculate square root of negative number", str(context.exception))

    def test_cube_positive_numbers(self):
        """Test cube operation with positive numbers."""
        self.assertEqual(cube(3), 27)
        self.assertEqual(cube(5), 125)
        self.assertAlmostEqual(cube(2.5), 15.625)

    def test_cube_negative_numbers(self):
        """Test cube operation with negative numbers."""
        self.assertEqual(cube(-3), -27)
        self.assertEqual(cube(-4), -64)

    def test_cube_zero(self):
        """Test cube of zero."""
        self.assertEqual(cube(0), 0)

    def test_cube_one(self):
        """Test cube of one."""
        self.assertEqual(cube(1), 1)
        self.assertEqual(cube(-1), -1)


if __name__ == "__main__":
    unittest.main()
