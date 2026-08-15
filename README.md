# Command-Line Calculator Application

## Overview

A robust command-line calculator application built in Python that supports basic arithmetic operations and advanced mathematical functions. The calculator provides an interactive interface with calculation history tracking and comprehensive error handling.

## Features

### Basic Operations (Binary - require two numbers)
- **Addition**: Add two numbers
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide one number by another (with zero-division protection)
- **Modulo**: Calculate the remainder of division

### Advanced Operations (Unary - require one number)
- **Square**: Calculate the square of a number (n²)
- **Square Root**: Calculate the square root of a number (√n)
- **Cube**: Calculate the cube of a number (n³)

### Additional Features
- **History Tracking**: View all previous calculations
- **History Management**: Clear calculation history
- **Interactive Interface**: User-friendly command-line interface
- **Error Handling**: Comprehensive validation and error messages
- **Help System**: Built-in help for available operations

## Installation

### Prerequisites
- Python 3.8 or higher

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd calculator-app
```

2. No additional dependencies required (uses Python standard library only)

## Usage

### Running the Calculator

```bash
python main.py
```

### Interactive Commands

#### Binary Operations (require two numbers):
```
add <a> <b>       - Add two numbers
subtract <a> <b>  - Subtract b from a
multiply <a> <b>  - Multiply two numbers
divide <a> <b>    - Divide a by b
modulo <a> <b>    - Calculate remainder of a divided by b
```

#### Unary Operations (require one number):
```
square <a>        - Calculate square of a (a²)
sqrt <a>          - Calculate square root of a (√a)
cube <a>          - Calculate cube of a (a³)
```

#### Utility Commands:
```
history           - Show calculation history
clear             - Clear calculation history
help              - Show help message
exit              - Exit calculator
```

### Examples

```bash
> add 5 3
Result: 8

> subtract 10 4
Result: 6

> multiply 7 6
Result: 42

> divide 15 3
Result: 5.0

> modulo 17 5
Result: 2

> square 4
Result: 16

> sqrt 25
Result: 5.0

> cube 3
Result: 27

> history
Calculation History:
  1. 5 + 3 = 8
  2. 10 - 4 = 6
  3. 7 * 6 = 42
  4. 15 / 3 = 5.0
  5. 17 % 5 = 2
  6. 4² = 16
  7. √25 = 5.0
  8. 3³ = 27
```

## Project Structure

```
calculator-app/
├── calculator/
│   ├── __init__.py         # Package initialization
│   ├── operations.py       # Mathematical operations
│   └── calculator.py       # Calculator class
├── tests/
│   ├── __init__.py
│   ├── test_operations.py  # Operations unit tests
│   └── test_calculator.py  # Calculator unit tests
├── main.py                 # Application entry point
├── README.md              # This file
└── .gitignore            # Git ignore rules
```

## Testing

### Running All Tests

```bash
python -m unittest discover tests
```

### Running Specific Test Files

```bash
# Test operations module
python -m unittest tests.test_operations

# Test calculator class
python -m unittest tests.test_calculator
```

### Test Coverage

The test suite includes:
- **43 unit tests** covering all operations
- Basic arithmetic operations (positive, negative, floating-point)
- Advanced operations (square, square root, cube)
- Error handling (division by zero, square root of negatives)
- Calculator class functionality
- History tracking and management
- Edge cases and boundary conditions

## Error Handling

The calculator handles various error conditions:

- **Division by Zero**: Prevented with clear error message
- **Modulo by Zero**: Prevented with clear error message
- **Square Root of Negative**: Prevented with validation
- **Invalid Operations**: Clear error message for unknown commands
- **Invalid Input**: Validation for non-numeric input
- **Missing Operands**: Validation for required number of arguments

## Code Quality

- **Type Hints**: Full type annotations for all functions
- **Docstrings**: Comprehensive documentation for all modules, classes, and functions
- **PEP 8 Compliant**: Follows Python style guidelines
- **Error Handling**: Robust exception handling throughout
- **Test Coverage**: Comprehensive unit test suite

## Technical Details

### Supported Number Types
- Integers
- Floating-point numbers
- Negative numbers

### Operation Precision
- Standard Python float precision
- Special handling for floating-point comparisons in tests

## Contributing

When contributing to this project:
1. Follow PEP 8 style guidelines
2. Add type hints to all new functions
3. Write comprehensive docstrings
4. Include unit tests for new features
5. Update README for new functionality

## License

This project is part of the KAN-105 Jira story implementation.

## Version History

- **v1.1.0**: Added cube operation support
- **v1.0.0**: Initial release with basic and advanced operations

## Support

For issues or questions:
1. Check the built-in help: `help` command
2. Review test cases for usage examples
3. Refer to operation docstrings for detailed documentation
