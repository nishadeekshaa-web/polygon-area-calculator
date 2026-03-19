class ExpressionSolver:
    """A class to solve mathematical expressions using OOP."""

    def __init__(self, expression):
        # Encapsulation: Storing the expression within the object
        self.__expression = expression
        self.__result = None

    def solve(self):
        """Evaluates the expression and stores the result."""
        try:
            # Using eval() safely in a controlled method
            self.__result = eval(self.__expression)
        except SyntaxError:
            self.__result = "Error: Invalid Syntax"
        except ZeroDivisionError:
            self.__result = "Error: Division by Zero"
        except Exception as e:
            self.__result = f"Error: {e}"

    def print_result(self):
        """Prints the expression and its calculated result."""
        print(f"Expression: {self.__expression}")
        print(f"Result: {self.__result}")
        print("-" * 20)

# --- Main Execution ---
if __name__ == "__main__":
    # Example 1: Basic Math
    exp1 = ExpressionSolver("10 + 5 * 2")
    exp1.solve()
    exp1.print_result()

    # Example 2: Complex Expression with Parentheses
    exp2 = ExpressionSolver("(100 - 50) / 2 + 10**2")
    exp2.solve()
    exp2.print_result()

    # Example 3: User Input Simulation
    user_input = input("Enter an expression: ") # E.g., 5 * (6 + 2)
    solver = ExpressionSolver(user_input)
    solver.solve()
    solver.print_result()