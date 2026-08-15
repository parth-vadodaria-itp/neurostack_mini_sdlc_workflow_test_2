"""Unit tests for Calculator class."""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Test cases for Calculator class."""

    def setUp(self):
        """Set up test calculator instance."""
        self.calc = Calculator()

    def test_calculator_initialization(self):
        """Test calculator initializes with empty history."""
        self.assertEqual(len(self.calc.history), 0)

    def test_add_operation(self):
        """Test add operation through calculator."""
        result = self.calc.calculate('add', 5, 3)
        self.assertEqual(result, 8)

    def test_subtract_operation(self):
        """Test subtract operation through calculator."""
        result = self.calc.calculate('subtract', 10, 4)
        self.assertEqual(result, 6)

    def test_multiply_operation(self):
        """Test multiply operation through calculator."""
        result = self.calc.calculate('multiply', 4, 5)
        self.assertEqual(result, 20)

    def test_divide_operation(self):
        """Test divide operation through calculator."""
        result = self.calc.calculate('divide', 10, 2)
        self.assertEqual(result, 5.0)

    def test_modulo_operation(self):
        """Test modulo operation through calculator."""
        result = self.calc.calculate('modulo', 10, 3)
        self.assertEqual(result, 1)

    def test_square_operation(self):
        """Test square operation through calculator."""
        result = self.calc.calculate('square', 5)
        self.assertEqual(result, 25)

    def test_square_root_operation(self):
        """Test square root operation through calculator."""
        result = self.calc.calculate('sqrt', 25)
        self.assertEqual(result, 5.0)

    def test_cube_operation(self):
        """Test cube operation through calculator."""
        result = self.calc.calculate('cube', 3)
        self.assertEqual(result, 27)

    def test_cube_negative_number(self):
        """Test cube operation with negative number."""
        result = self.calc.calculate('cube', -4)
        self.assertEqual(result, -64)

    def test_invalid_operation(self):
        """Test invalid operation raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.calc.calculate('invalid', 5, 3)
        self.assertIn("Invalid operation", str(context.exception))

    def test_missing_second_operand(self):
        """Test binary operation without second operand raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.calc.calculate('add', 5)
        self.assertIn("requires two operands", str(context.exception))

    def test_history_tracking(self):
        """Test calculation history is tracked correctly."""
        self.calc.calculate('add', 5, 3)
        self.calc.calculate('multiply', 4, 2)
        self.calc.calculate('square', 5)
        self.calc.calculate('cube', 3)

        history = self.calc.get_history()
        self.assertEqual(len(history), 4)
        self.assertIn('5 + 3 = 8', history[0])
        self.assertIn('4 * 2 = 8', history[1])
        self.assertIn('5² = 25', history[2])
        self.assertIn('3³ = 27', history[3])

    def test_clear_history(self):
        """Test clearing calculation history."""
        self.calc.calculate('add', 5, 3)
        self.calc.calculate('square', 4)
        self.calc.calculate('cube', 2)
        self.assertEqual(len(self.calc.get_history()), 3)

        self.calc.clear_history()
        self.assertEqual(len(self.calc.get_history()), 0)

    def test_case_insensitive_operations(self):
        """Test operations are case-insensitive."""
        result1 = self.calc.calculate('ADD', 5, 3)
        result2 = self.calc.calculate('Add', 5, 3)
        result3 = self.calc.calculate('add', 5, 3)

        self.assertEqual(result1, result2)
        self.assertEqual(result2, result3)

    def test_divide_by_zero(self):
        """Test divide by zero error handling."""
        with self.assertRaises(ValueError):
            self.calc.calculate('divide', 10, 0)

    def test_square_root_negative(self):
        """Test square root of negative number error handling."""
        with self.assertRaises(ValueError):
            self.calc.calculate('sqrt', -1)


if __name__ == "__main__":
    unittest.main()
