value = input("Enter an integer: ")
try:
    number = int(value)
    print("Integer value:", number)
except ValueError:
    print("That is not a valid integer")
