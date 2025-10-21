import math

class Calculator:
    def __init__(self):
        # Dictionary storing operations and their corresponding functions
        self.operations = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y if y != 0 else "Error: Division by zero!"
        }

    def add_operation(self, symbol, function):
        """Add a new operation to the dictionary"""
        self.operations[symbol] = function

    def calculate(self, num1, operator, num2=None):
        """Perform calculation with error handling"""
        try:
            # Validate that num1 and num2 are numbers
            if not isinstance(num1, (int, float)):
                raise ValueError("First input is not a number.")

            # For single-argument functions like sqrt or log
            if operator in ['sqrt', 'log']:
                if num2 is not None:
                    raise ValueError(f"The operation '{operator}' requires only one argument.")
                return self.operations[operator](num1)

            # For regular two-argument operations
            if not isinstance(num2, (int, float)):
                raise ValueError("Second input is not a number.")

            if operator not in self.operations:
                raise ValueError(f"Invalid operator '{operator}'.")

            # Perform the calculation
            result = self.operations[operator](num1, num2)
            return result

        except Exception as e:
            print("Error:", e)
            raise

# ✅ Create an instance of the Calculator class
calc = Calculator()

# ✅ Add advanced mathematical operations
calc.add_operation('^', lambda x, y: math.pow(x, y))  # Exponentiation
calc.add_operation('sqrt', lambda x: math.sqrt(x))    # Square root
calc.add_operation('log', lambda x: math.log(x))      # Natural logarithm

# ✅ Main program loop
while True:
    print("\n--- Calculator ---")
    print("Available operations:", ', '.join(calc.operations.keys()))
    print("Type 'exit' to quit.")

    op = input("Enter operation symbol: ").strip()
    if op.lower() == 'exit':
        print("Exiting calculator. Goodbye!")
        break

    try:
        num1 = float(input("Enter the first number: "))

        # For single-argument operations like sqrt or log
        if op in ['sqrt', 'log']:
            result = calc.calculate(num1, op)
        else:
            num2 = float(input("Enter the second number: "))
            result = calc.calculate(num1, op, num2)

        print("Result:", result)
    except Exception as e:
        print("An error occurred:", e)
