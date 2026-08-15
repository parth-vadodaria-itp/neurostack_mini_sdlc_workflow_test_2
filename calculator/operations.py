"""Mathematical operations module for the calculator application.

This module provides functions for basic and advanced mathematical operations
including addition, subtraction, multiplication, division, modulo, square,
and square root calculations.
"""

import math
from typing import Union


class DivisionByZeroError(Exception):
    """Custom exception for division by zero attempts."""
    pass


class InvalidInputError(Exception):
    """Custom exception for invalid mathematical input."""
    pass


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Subtract second number from first number.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Divide first number by second number.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        Quotient of a divided by b
        
    Raises:
        DivisionByZeroError: If b is zero
    """
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return a / b


def modulo(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Calculate modulo (remainder) of first number divided by second.
    
    Args:
        a: Dividend
        b: Divisor
        
    Returns:
        Remainder of a divided by b
        
    Raises:
        DivisionByZeroError: If b is zero
    """
    if b == 0:
        raise DivisionByZeroError("Cannot perform modulo with zero")
    return a % b


def square(a: Union[int, float]) -> Union[int, float]:
    """Calculate the square of a number.
    
    Args:
        a: Number to square
        
    Returns:
        Square of a (a²)
    """
    return a ** 2


def square_root(a: Union[int, float]) -> float:
    """Calculate the square root of a number.
    
    Args:
        a: Number to calculate square root of
        
    Returns:
        Square root of a
        
    Raises:
        InvalidInputError: If a is negative
    """
    if a < 0:
        raise InvalidInputError("Cannot calculate square root of a negative number")
    return math.sqrt(a)
