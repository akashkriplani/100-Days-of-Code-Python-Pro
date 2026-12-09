"""A simple interactive calculator supporting basic arithmetic operations."""

from utils.clear_console import clear

logo = """
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

def modulus(n1, n2):
    return n1 % n2

calculator_operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "%": modulus
}

def calculator():
    print(logo)
    keep_calculating = True
    num1 = float(input("What's the first number?: "))

    while keep_calculating:
        operation_symbol = input("Pick an operation (+, -, *, /, %): ")
        num2 = float(input("What's the second number?: "))

        operation_function = calculator_operations[operation_symbol]
        result = operation_function(num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {result}")
        choice = input(f"Type 'y' to continue calculating with the {result}, or 'n' to start a new calculation or 'q' to quit: ")
        if choice == "y":
            num1 = result
        elif choice == "q":
            keep_calculating = False
        else:
            keep_calculating = False
            clear()
            calculator()

calculator()

        

