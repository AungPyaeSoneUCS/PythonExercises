def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Quotient:", divide(a, b))
