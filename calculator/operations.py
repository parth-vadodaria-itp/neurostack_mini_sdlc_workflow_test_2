"""Mathematical operations module.

Provides basic and advanced mathematical operations with proper error handling.
"""

from typing import Union
import math


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b

    Examples:
        >>> add(5, 3)
        8
        >>> add(2.5, 1.5)
        4.0
    """
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Subtract second number from first number.

    Args:
        a: First number (minuend)
        b: Second number (subtrahend)

    Returns:
        Difference of a and b

    Examples:
        >>> subtract(10, 4)
        6
        >>> subtract(5.5, 2.3)
        3.2
    """
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Product of a and b

    Examples:
        >>> multiply(4, 5)
        20
        >>> multiply(2.5, 4)
        10.0
    """
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Divide first number by second number.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Quotient of a divided by b

    Raises:
        ValueError: If divisor (b) is zero

    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(7, 2)
        3.5
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def modulo(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Calculate modulo (remainder) of division.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Remainder when a is divided by b

    Raises:
        ValueError: If divisor (b) is zero

    Examples:
        >>> modulo(10, 3)
        1
        >>> modulo(17, 5)
        2
    """
    if b == 0:
        raise ValueError("Cannot calculate modulo with zero divisor")
    return a % b


def square(a: Union[int, float]) -> Union[int, float]:
    """Calculate the square of a number.

    Args:
        a: Number to square

    Returns:
        Square of a (a²)

    Examples:
        >>> square(5)
        25
        >>> square(3.5)
        12.25
    """
    return a ** 2


def square_root(a: Union[int, float]) -> float:
    """Calculate the square root of a number.

    Args:
        a: Number to calculate square root of

    Returns:
        Square root of a

    Raises:
        ValueError: If a is negative

    Examples:
        >>> square_root(25)
        5.0
        >>> square_root(2)
        1.4142135623730951
    """
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(a)


def cube(a: Union[int, float]) -> Union[int, float]:
    """Calculate the cube of a number.

    Args:
        a: Number to cube

    Returns:
        Cube of a (a³)

    Examples:
        >>> cube(3)
        27
        >>> cube(2.5)
        15.625
        >>> cube(-4)
        -64
    """
    return a ** 3
