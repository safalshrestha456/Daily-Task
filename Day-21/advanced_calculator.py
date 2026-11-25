# ============================================================================
# Day 21: Advanced Scientific & Standard Calculator
# Topic: Functions, Return Values, Error Handling & Math Operations
# ============================================================================

import math


class AdvancedCalculator:
    """
    A versatile calculator supporting standard arithmetic, exponential,
    and scientific functions with calculation history memory.
    """

    def __init__(self):
        self.history = []

    def log_operation(self, expression, result):
        """Record calculation in history stack."""
        entry = f"{expression} = {result}"
        self.history.append(entry)
        return result

    # --- Basic Arithmetic ---

    def add(self, a, b):
        return self.log_operation(f"{a} + {b}", a + b)

    def subtract(self, a, b):
        return self.log_operation(f"{a} - {b}", a - b)

    def multiply(self, a, b):
        return self.log_operation(f"{a} * {b}", a * b)

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return self.log_operation(f"{a} / {b}", a / b)

    def floor_divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot floor-divide by zero!")
        return self.log_operation(f"{a} // {b}", a // b)

    def modulus(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot calculate remainder with divisor 0!")
        return self.log_operation(f"{a} % {b}", a % b)

    def power(self, base, exponent):
        return self.log_operation(f"{base} ^ {exponent}", base ** exponent)

    # --- Scientific Functions ---

    def square_root(self, n):
        if n < 0:
            raise ValueError("Cannot calculate square root of a negative real number!")
        return self.log_operation(f"√({n})", math.sqrt(n))

    def factorial(self, n):
        if n < 0 or not isinstance(n, int):
            raise ValueError("Factorial is only defined for non-negative integers!")
        return self.log_operation(f"{n}!", math.factorial(n))

    def log10(self, n):
        if n <= 0:
            raise ValueError("Logarithm argument must be strictly positive!")
        return self.log_operation(f"log10({n})", math.log10(n))

    def percentage(self, part, whole):
        if whole == 0:
            raise ZeroDivisionError("Whole cannot be zero when calculating percentage!")
        res = (part / whole) * 100
        return self.log_operation(f"({part} / {whole}) * 100", f"{res:.2f}%")

    def show_history(self):
        """Print all previous calculations stored in memory."""
        print("\n" + "=" * 45)
        print("          CALCULATION HISTORY")
        print("=" * 45)
        if not self.history:
            print("No calculations performed yet.")
        else:
            for idx, item in enumerate(self.history, start=1):
                print(f" {idx:>2}. {item}")
        print("=" * 45 + "\n")


def display_menu():
    """Print calculator operations menu."""
    print("\n" + "=" * 50)
    print("           PYTHON ADVANCED CALCULATOR")
    print("=" * 50)
    print(" 1. Add (a + b)            7. Exponent (a ^ b)")
    print(" 2. Subtract (a - b)       8. Square Root (√n)")
    print(" 3. Multiply (a * b)       9. Factorial (n!)")
    print(" 4. Divide (a / b)         10. Percentage ((part/whole)*100)")
    print(" 5. Floor Divide (a // b)  11. View History")
    print(" 6. Modulus (a % b)        12. Exit Calculator")
    print("=" * 50)


def run_interactive_calculator():
    calc = AdvancedCalculator()

    # Pre-populate sample calculations
    calc.add(25, 47)
    calc.multiply(14, 6)
    calc.power(2, 8)
    calc.square_root(144)

    print("Initial demonstration calculations completed.")
    calc.show_history()


if __name__ == "__main__":
    run_interactive_calculator()
