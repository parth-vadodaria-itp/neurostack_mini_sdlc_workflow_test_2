"""Main Calculator class implementing command-line calculator functionality."""

from typing import Union, Optional
from .operations import (
    add,
    subtract,
    multiply,
    divide,
    modulo,
    square,
    square_root,
    cube,
)


class Calculator:
    """Command-line calculator supporting basic and advanced operations.

    Supports operations:
    - Basic: add, subtract, multiply, divide
    - Advanced: modulo, square, square_root, cube

    Attributes:
        history: List of calculation history entries
    """

    def __init__(self) -> None:
        """Initialize calculator with empty history."""
        self.history: list[str] = []

    def calculate(
        self, operation: str, a: Union[int, float], b: Optional[Union[int, float]] = None
    ) -> Union[int, float]:
        """Perform calculation based on operation type.

        Args:
            operation: Operation to perform (add, subtract, multiply, divide,
                      modulo, square, sqrt, cube)
            a: First operand (or only operand for unary operations)
            b: Second operand (required for binary operations)

        Returns:
            Result of the calculation

        Raises:
            ValueError: If operation is invalid or required operands are missing

        Examples:
            >>> calc = Calculator()
            >>> calc.calculate('add', 5, 3)
            8
            >>> calc.calculate('square', 4)
            16
            >>> calc.calculate('cube', 3)
            27
        """
        operation = operation.lower()

        # Unary operations (single operand)
        if operation in ['square', 'sqrt', 'cube']:
            if operation == 'square':
                result = square(a)
                self._add_to_history(f"{a}² = {result}")
            elif operation == 'sqrt':
                result = square_root(a)
                self._add_to_history(f"√{a} = {result}")
            elif operation == 'cube':
                result = cube(a)
                self._add_to_history(f"{a}³ = {result}")
            return result

        # Binary operations (two operands)
        if b is None:
            raise ValueError(f"Operation '{operation}' requires two operands")

        operations_map = {
            'add': (add, '+'),
            'subtract': (subtract, '-'),
            'multiply': (multiply, '*'),
            'divide': (divide, '/'),
            'modulo': (modulo, '%'),
        }

        if operation not in operations_map:
            raise ValueError(
                f"Invalid operation: {operation}. "
                f"Supported: add, subtract, multiply, divide, modulo, square, sqrt, cube"
            )

        func, symbol = operations_map[operation]
        result = func(a, b)
        self._add_to_history(f"{a} {symbol} {b} = {result}")
        return result

    def _add_to_history(self, entry: str) -> None:
        """Add calculation to history.

        Args:
            entry: History entry string
        """
        self.history.append(entry)

    def get_history(self) -> list[str]:
        """Get calculation history.

        Returns:
            List of calculation history entries
        """
        return self.history.copy()

    def clear_history(self) -> None:
        """Clear calculation history."""
        self.history.clear()
