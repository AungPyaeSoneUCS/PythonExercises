a = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
b = float(input("Enter second number: "))
operations = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b,
              "/": lambda: a / b if b else "Cannot divide by zero"}
print("Result:", operations.get(op, lambda: "Unknown operator")())
