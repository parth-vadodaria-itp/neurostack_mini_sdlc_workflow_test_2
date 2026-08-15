"""Calculator package.

A command-line calculator application supporting basic and advanced
mathematical operations.
"""

__version__ = "1.0.0"
__author__ = "NeuroStack Development Team"

from calculator.calculator import Calculator
from calculator.operations import (
    add, subtract, multiply, divide, modulo, square, square_root,
    DivisionByZeroError, InvalidInputError
)

__all__ = [
    'Calculator',
    'add',
    'subtract',
    'multiply',
    'divide',
    'modulo',
    'square',
    'square_root',
    'DivisionByZeroError',
    'InvalidInputError'
]
