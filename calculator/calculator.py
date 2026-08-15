"""Main calculator application module.

This module provides the Calculator class which handles user interaction,
input validation, and orchestrates the mathematical operations.
"""

from typing import Optional, Callable, Dict
from calculator.operations import (
    add, subtract, multiply, divide, modulo, square, square_root,
    DivisionByZeroError, InvalidInputError
)


class Calculator:
    """Command-line calculator application.
    
    Provides an interactive menu system for performing basic and advanced
    mathematical operations with comprehensive error handling.
    """
    
    # Menu display constants
    MENU_HEADER = "\n" + "=" * 50
    MENU_TITLE = "CALCULATOR APPLICATION"
    MENU_SEPARATOR = "=" * 50
    
    def __init__(self) -> None:
        """Initialize the calculator with available operations."""
        self.operations: Dict[str, Dict[str, any]] = {
            '1': {'name': 'Addition', 'func': add, 'inputs': 2},
            '2': {'name': 'Subtraction', 'func': subtract, 'inputs': 2},
            '3': {'name': 'Multiplication', 'func': multiply, 'inputs': 2},
            '4': {'name': 'Division', 'func': divide, 'inputs': 2},
            '5': {'name': 'Modulo', 'func': modulo, 'inputs': 2},
            '6': {'name': 'Square', 'func': square, 'inputs': 1},
            '7': {'name': 'Square Root', 'func': square_root, 'inputs': 1},
            '0': {'name': 'Exit', 'func': None, 'inputs': 0}
        }
    
    def display_menu(self) -> None:
        """Display the calculator menu with all available operations."""
        print(self.MENU_HEADER)
        print(f"{self.MENU_TITLE:^50}")
        print(self.MENU_SEPARATOR)
        print("\nBasic Operations:")
        print("  1. Addition")
        print("  2. Subtraction")
        print("  3. Multiplication")
        print("  4. Division")
        print("\nAdvanced Operations:")
        print("  5. Modulo")
        print("  6. Square")
        print("  7. Square Root")
        print("\n  0. Exit")
        print(self.MENU_SEPARATOR)
    
    def get_numeric_input(self, prompt: str) -> float:
        """Get and validate numeric input from user.
        
        Args:
            prompt: Message to display to user
            
        Returns:
            Valid numeric value entered by user
            
        Raises:
            ValueError: If input cannot be converted to a number
        """
        while True:
            try:
                value = input(prompt)
                return float(value)
            except ValueError:
                print("Error: Invalid input. Please enter a valid number.")
    
    def get_operation_choice(self) -> str:
        """Get user's operation choice from the menu.
        
        Returns:
            Valid operation choice as string
        """
        while True:
            choice = input("\nSelect an operation (0-7): ")
            if choice in self.operations:
                return choice
            else:
                print("Error: Invalid choice. Please select a number between 0 and 7.")
    
    def execute_operation(self, choice: str) -> Optional[bool]:
        """Execute the selected operation.
        
        Args:
            choice: The operation choice selected by user
            
        Returns:
            False if user chose to exit, None otherwise
        """
        operation = self.operations[choice]
        
        # Handle exit
        if choice == '0':
            print("\nThank you for using the Calculator. Goodbye!")
            return False
        
        # Get required inputs based on operation
        try:
            if operation['inputs'] == 1:
                num = self.get_numeric_input("Enter a number: ")
                result = operation['func'](num)
            else:  # 2 inputs
                num1 = self.get_numeric_input("Enter first number: ")
                num2 = self.get_numeric_input("Enter second number: ")
                result = operation['func'](num1, num2)
            
            # Display result
            print(f"\n{'Result:':<15} {result}")
            
        except DivisionByZeroError as e:
            print(f"\nError: {e}")
            print("Please try again with different numbers.")
        except InvalidInputError as e:
            print(f"\nError: {e}")
            print("Please try again with valid input.")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again.")
        
        return None
    
    def run(self) -> None:
        """Run the main calculator loop.
        
        Displays menu, accepts user input, and executes operations until
        user chooses to exit.
        """
        print("\nWelcome to the Calculator Application!")
        
        while True:
            self.display_menu()
            choice = self.get_operation_choice()
            
            result = self.execute_operation(choice)
            if result is False:
                break
            
            # Pause before showing menu again
            input("\nPress Enter to continue...")
