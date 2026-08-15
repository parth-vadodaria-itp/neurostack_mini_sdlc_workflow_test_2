#!/usr/bin/env python3
"""Command-line calculator application entry point.

Provides an interactive command-line interface for performing
basic and advanced mathematical operations.
"""

import sys
from typing import Optional
from calculator import Calculator


def print_help() -> None:
    """Display help information about available operations."""
    help_text = """
    Calculator Operations:
    
    Binary Operations (require two numbers):
      add <a> <b>       - Add two numbers
      subtract <a> <b>  - Subtract b from a
      multiply <a> <b>  - Multiply two numbers
      divide <a> <b>    - Divide a by b
      modulo <a> <b>    - Calculate remainder of a divided by b
    
    Unary Operations (require one number):
      square <a>        - Calculate square of a (a²)
      sqrt <a>          - Calculate square root of a (√a)
      cube <a>          - Calculate cube of a (a³)
    
    Other Commands:
      history           - Show calculation history
      clear             - Clear calculation history
      help              - Show this help message
      exit              - Exit calculator
    
    Examples:
      > add 5 3
      Result: 8
      
      > square 4
      Result: 16
      
      > cube 3
      Result: 27
      
      > sqrt 25
      Result: 5.0
    """
    print(help_text)


def parse_number(value: str) -> Optional[float]:
    """Parse string to number.

    Args:
        value: String representation of number

    Returns:
        Float value or None if parsing fails
    """
    try:
        # Try integer first
        if '.' not in value:
            return int(value)
        return float(value)
    except ValueError:
        return None


def main() -> None:
    """Run the interactive calculator application."""
    calculator = Calculator()
    print("\n=== Command-Line Calculator ===")
    print("Type 'help' for available operations or 'exit' to quit\n")

    while True:
        try:
            user_input = input("> ").strip()

            if not user_input:
                continue

            parts = user_input.split()
            command = parts[0].lower()

            # Handle special commands
            if command == 'exit':
                print("Goodbye!")
                sys.exit(0)

            if command == 'help':
                print_help()
                continue

            if command == 'history':
                history = calculator.get_history()
                if not history:
                    print("No calculation history")
                else:
                    print("\nCalculation History:")
                    for i, entry in enumerate(history, 1):
                        print(f"  {i}. {entry}")
                print()
                continue

            if command == 'clear':
                calculator.clear_history()
                print("History cleared\n")
                continue

            # Handle calculation operations
            unary_operations = ['square', 'sqrt', 'cube']
            binary_operations = ['add', 'subtract', 'multiply', 'divide', 'modulo']

            if command in unary_operations:
                if len(parts) != 2:
                    print(f"Error: '{command}' requires exactly 1 number\n")
                    continue

                a = parse_number(parts[1])
                if a is None:
                    print(f"Error: Invalid number '{parts[1]}'\n")
                    continue

                result = calculator.calculate(command, a)
                print(f"Result: {result}\n")

            elif command in binary_operations:
                if len(parts) != 3:
                    print(f"Error: '{command}' requires exactly 2 numbers\n")
                    continue

                a = parse_number(parts[1])
                b = parse_number(parts[2])

                if a is None:
                    print(f"Error: Invalid number '{parts[1]}'\n")
                    continue
                if b is None:
                    print(f"Error: Invalid number '{parts[2]}'\n")
                    continue

                result = calculator.calculate(command, a, b)
                print(f"Result: {result}\n")

            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available operations\n")

        except ValueError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
