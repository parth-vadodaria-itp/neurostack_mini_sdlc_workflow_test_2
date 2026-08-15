"""Unit tests for calculator operations module.

Tests all mathematical operations including edge cases and error handling.
"""

import unittest
import math
from calculator.operations import (
    add, subtract, multiply, divide, modulo, square, square_root,
    DivisionByZeroError, InvalidInputError
)


class TestBasicOperations(unittest.TestCase):
    """Test cases for basic mathematical operations."""
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(10.5, 2.5), 13.0)
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        self.assertEqual(add(-5, -3), -8)
        self.assertEqual(add(-5, 3), -2)
    
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        self.assertEqual(subtract(10, 3), 7)
        self.assertEqual(subtract(5.5, 2.5), 3.0)
    
    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers."""
        self.assertEqual(subtract(-5, -3), -2)
        self.assertEqual(subtract(5, -3), 8)
    
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        self.assertEqual(multiply(5, 3), 15)
        self.assertEqual(multiply(2.5, 4), 10.0)
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        self.assertEqual(multiply(-5, 3), -15)
        self.assertEqual(multiply(-5, -3), 15)
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)
    
    def test_divide_positive_numbers(self):
        """Test division of positive numbers."""
        self.assertEqual(divide(10, 2), 5.0)
        self.assertEqual(divide(7, 2), 3.5)
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        self.assertEqual(divide(-10, 2), -5.0)
        self.assertEqual(divide(10, -2), -5.0)
        self.assertEqual(divide(-10, -2), 5.0)
    
    def test_divide_by_zero(self):
        """Test division by zero raises error."""
        with self.assertRaises(DivisionByZeroError):
            divide(10, 0)
        with self.assertRaises(DivisionByZeroError):
            divide(0, 0)


class TestAdvancedOperations(unittest.TestCase):
    """Test cases for advanced mathematical operations."""
    
    def test_modulo_positive_numbers(self):
        """Test modulo with positive numbers."""
        self.assertEqual(modulo(10, 3), 1)
        self.assertEqual(modulo(15, 4), 3)
        self.assertEqual(modulo(10, 5), 0)
    
    def test_modulo_negative_numbers(self):
        """Test modulo with negative numbers."""
        self.assertEqual(modulo(-10, 3), 2)
        self.assertEqual(modulo(10, -3), -2)
    
    def test_modulo_by_zero(self):
        """Test modulo by zero raises error."""
        with self.assertRaises(DivisionByZeroError):
            modulo(10, 0)
    
    def test_square_positive_numbers(self):
        """Test square of positive numbers."""
        self.assertEqual(square(5), 25)
        self.assertEqual(square(3.5), 12.25)
        self.assertEqual(square(0), 0)
    
    def test_square_negative_numbers(self):
        """Test square of negative numbers."""
        self.assertEqual(square(-5), 25)
        self.assertEqual(square(-3), 9)
    
    def test_square_root_positive_numbers(self):
        """Test square root of positive numbers."""
        self.assertEqual(square_root(25), 5.0)
        self.assertEqual(square_root(16), 4.0)
        self.assertAlmostEqual(square_root(2), math.sqrt(2))
    
    def test_square_root_zero(self):
        """Test square root of zero."""
        self.assertEqual(square_root(0), 0.0)
    
    def test_square_root_negative_number(self):
        """Test square root of negative number raises error."""
        with self.assertRaises(InvalidInputError):
            square_root(-25)


class TestEdgeCases(unittest.TestCase):
    """Test cases for edge cases and special values."""
    
    def test_operations_with_zero(self):
        """Test operations with zero."""
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(subtract(0, 0), 0)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(square(0), 0)
    
    def test_operations_with_floats(self):
        """Test operations with floating point numbers."""
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=10)
        self.assertAlmostEqual(divide(1, 3), 0.333333, places=5)
    
    def test_operations_with_large_numbers(self):
        """Test operations with large numbers."""
        self.assertEqual(add(1e10, 1e10), 2e10)
        self.assertEqual(multiply(1e6, 1e6), 1e12)


if __name__ == '__main__':
    unittest.main()
