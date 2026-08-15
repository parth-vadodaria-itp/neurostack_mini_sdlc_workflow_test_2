"""Entry point for the calculator application.

This script initializes and runs the calculator application.
"""

from calculator.calculator import Calculator


def main() -> None:
    """Initialize and run the calculator application."""
    calculator = Calculator()
    calculator.run()


if __name__ == "__main__":
    main()
