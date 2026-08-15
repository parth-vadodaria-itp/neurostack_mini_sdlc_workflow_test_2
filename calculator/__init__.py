"""Calculator package for basic and advanced mathematical operations.

This package provides a command-line calculator with support for:
- Basic operations: addition, subtraction, multiplication, division
- Advanced operations: modulo, square, square root, cube
"""

from .calculator import Calculator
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

__version__ = "1.1.0"
__all__ = [
    "Calculator",
    "add",
    "subtract",
    "multiply",
    "divide",
    "modulo",
    "square",
    "square_root",
    "cube",
]
