# Calculator Application

A command-line calculator application built with Python that supports basic and advanced mathematical operations.

## Features

### Basic Operations
- **Addition**: Add two numbers
- **Subtraction**: Subtract second number from first
- **Multiplication**: Multiply two numbers
- **Division**: Divide first number by second

### Advanced Operations
- **Modulo**: Calculate remainder of division
- **Square**: Calculate square of a number
- **Square Root**: Calculate square root of a number

### Additional Features
- Interactive menu system
- Comprehensive error handling
- Input validation
- Division by zero protection
- Negative square root prevention
- User-friendly error messages
- Continuous operation until exit

## Requirements

- Python 3.7 or higher
- No external dependencies required (uses standard library only)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/parth-vadodaria-itp/neurostack_mini_sdlc_workflow_test_2.git
cd neurostack_mini_sdlc_workflow_test_2
```

2. Verify Python installation:
```bash
python --version
```

## Usage

### Running the Application

Execute the main script:
```bash
python main.py
```

### Using the Calculator

1. The application will display a menu with available operations
2. Enter the number corresponding to your desired operation (0-7)
3. Provide the required numeric input(s)
4. View the calculated result
5. Press Enter to return to the menu
6. Select option 0 to exit the application

### Example Session

```
Welcome to the Calculator Application!

==================================================
           CALCULATOR APPLICATION
==================================================

Basic Operations:
  1. Addition
  2. Subtraction
  3. Multiplication
  4. Division

Advanced Operations:
  5. Modulo
  6. Square
  7. Square Root

  0. Exit
==================================================

Select an operation (0-7): 1
Enter first number: 15
Enter second number: 7

Result:         22.0

Press Enter to continue...
```

## Project Structure

```
.
├── calculator/
│   ├── __init__.py          # Package initialization
│   ├── calculator.py        # Main Calculator class
│   └── operations.py        # Mathematical operations
├── tests/
│   ├── __init__.py          # Test package initialization
│   ├── test_operations.py   # Unit tests for operations
│   └── test_calculator.py   # Integration tests for calculator
├── main.py                  # Application entry point
└── README.md                # This file
```

## Running Tests

The project includes comprehensive unit and integration tests.

### Run all tests:
```bash
python -m unittest discover tests
```

### Run specific test file:
```bash
python -m unittest tests.test_operations
python -m unittest tests.test_calculator
```

### Run tests with verbose output:
```bash
python -m unittest discover tests -v
```

## Error Handling

The application handles the following error scenarios:

- **Invalid numeric input**: Prompts user to enter a valid number
- **Division by zero**: Displays error message and continues
- **Modulo by zero**: Displays error message and continues
- **Negative square root**: Displays error message and continues
- **Invalid menu choice**: Prompts user to select a valid option

## Development

### Code Style

- Follows PEP 8 style guidelines
- Uses type hints for all functions
- Includes comprehensive docstrings
- Maintains single responsibility principle

### Adding New Operations

To add a new operation:

1. Add the function to `calculator/operations.py`
2. Update the `operations` dictionary in `calculator/calculator.py`
3. Add corresponding tests in `tests/test_operations.py`
4. Update the menu display in `Calculator.display_menu()`

## Acceptance Criteria Status

✅ User can select any supported operation from the menu  
✅ Addition returns the correct result  
✅ Subtraction returns the correct result  
✅ Multiplication returns the correct result  
✅ Division returns the correct result  
✅ Modulo returns the correct result  
✅ Square returns the square of the entered number  
✅ Square root returns the correct value for valid input  
✅ Division by zero and modulo by zero are handled gracefully  
✅ Invalid user input is handled without crashing  
✅ User can exit the application using the provided menu option  

## License

This project is part of the NeuroStack SDLC workflow demonstration.

## Author

NeuroStack Development Team

## Version

1.0.0
