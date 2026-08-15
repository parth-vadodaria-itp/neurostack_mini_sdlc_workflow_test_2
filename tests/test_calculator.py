"""Integration tests for the Calculator class.

Tests the overall calculator functionality and user interaction flows.
"""

import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from calculator.calculator import Calculator


class TestCalculatorMenu(unittest.TestCase):
    """Test cases for calculator menu and display."""
    
    def setUp(self):
        """Set up test calculator instance."""
        self.calculator = Calculator()
    
    def test_calculator_initialization(self):
        """Test calculator initializes with correct operations."""
        self.assertIn('1', self.calculator.operations)
        self.assertIn('0', self.calculator.operations)
        self.assertEqual(len(self.calculator.operations), 8)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_display_menu(self, mock_stdout):
        """Test menu display contains all operations."""
        self.calculator.display_menu()
        output = mock_stdout.getvalue()
        
        self.assertIn('CALCULATOR APPLICATION', output)
        self.assertIn('Addition', output)
        self.assertIn('Subtraction', output)
        self.assertIn('Multiplication', output)
        self.assertIn('Division', output)
        self.assertIn('Modulo', output)
        self.assertIn('Square', output)
        self.assertIn('Square Root', output)
        self.assertIn('Exit', output)


class TestCalculatorInput(unittest.TestCase):
    """Test cases for calculator input handling."""
    
    def setUp(self):
        """Set up test calculator instance."""
        self.calculator = Calculator()
    
    @patch('builtins.input', return_value='42.5')
    def test_get_numeric_input_valid(self, mock_input):
        """Test getting valid numeric input."""
        result = self.calculator.get_numeric_input("Enter number: ")
        self.assertEqual(result, 42.5)
    
    @patch('builtins.input', side_effect=['invalid', 'abc', '25'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_numeric_input_invalid_then_valid(self, mock_stdout, mock_input):
        """Test numeric input validation with retries."""
        result = self.calculator.get_numeric_input("Enter number: ")
        self.assertEqual(result, 25.0)
        output = mock_stdout.getvalue()
        self.assertIn('Invalid input', output)
    
    @patch('builtins.input', return_value='3')
    def test_get_operation_choice_valid(self, mock_input):
        """Test getting valid operation choice."""
        result = self.calculator.get_operation_choice()
        self.assertEqual(result, '3')
    
    @patch('builtins.input', side_effect=['9', 'invalid', '1'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_operation_choice_invalid_then_valid(self, mock_stdout, mock_input):
        """Test operation choice validation with retries."""
        result = self.calculator.get_operation_choice()
        self.assertEqual(result, '1')
        output = mock_stdout.getvalue()
        self.assertIn('Invalid choice', output)


class TestCalculatorOperations(unittest.TestCase):
    """Test cases for calculator operation execution."""
    
    def setUp(self):
        """Set up test calculator instance."""
        self.calculator = Calculator()
    
    @patch('builtins.input', side_effect=['10', '5'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_execute_addition(self, mock_stdout, mock_input):
        """Test executing addition operation."""
        self.calculator.execute_operation('1')
        output = mock_stdout.getvalue()
        self.assertIn('15', output)
    
    @patch('builtins.input', side_effect=['10', '0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_execute_division_by_zero(self, mock_stdout, mock_input):
        """Test division by zero error handling."""
        self.calculator.execute_operation('4')
        output = mock_stdout.getvalue()
        self.assertIn('Cannot divide by zero', output)
    
    @patch('builtins.input', return_value='-25')
    @patch('sys.stdout', new_callable=StringIO)
    def test_execute_square_root_negative(self, mock_stdout, mock_input):
        """Test square root of negative number error handling."""
        self.calculator.execute_operation('7')
        output = mock_stdout.getvalue()
        self.assertIn('Cannot calculate square root of a negative number', output)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_execute_exit(self, mock_stdout):
        """Test exit operation."""
        result = self.calculator.execute_operation('0')
        self.assertFalse(result)
        output = mock_stdout.getvalue()
        self.assertIn('Goodbye', output)


if __name__ == '__main__':
    unittest.main()
