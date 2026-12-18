# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate():
    print("\nOperations: +, -, *, /, power, sqrt, log, sin, cos, tan")
    operation = input("Choose operation: ").strip().lower()

    try:
        if operation in ("sqrt", "log", "sin", "cos", "tan"):
            value = float(input("Enter number: "))
            if operation == "sqrt":
                if value < 0:
                    raise NegativeSqrtError("Cannot calculate square root of a negative number.")
                result = math.sqrt(value)
            elif operation == "log":
                if value <= 0:
                    raise ValueError("Logarithm requires a number greater than zero.")
                result = math.log(value)
            else:
                radians = math.radians(value)
                result = {"sin": math.sin, "cos": math.cos, "tan": math.tan}[operation](radians)
        elif operation in ("+", "-", "*", "/", "power"):
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if operation == "+":
                result = a + b
            elif operation == "-":
                result = a - b
            elif operation == "*":
                result = a * b
            elif operation == "/":
                result = a / b
            else:
                result = a ** b
        else:
            print("Unknown operation.")
            return
        history.append(f"{operation}: {result}")
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
    finally:
        print("Audit status: calculation attempt completed.")

def main():
    while True:
        print("\n--- SCIENTIFIC CALCULATOR ---")
        print("1. Calculate  2. View history  0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            calculate()
        elif choice == "2":
            print("\n".join(history) if history else "No successful calculations yet.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option.")

if __name__ == "__main__":
    main()
