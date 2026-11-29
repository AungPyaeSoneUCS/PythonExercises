value = input("Enter a decimal number: ")
try:
    number = float(value)
    print("Float value:", number)
except ValueError:
    print("That is not a valid number")
