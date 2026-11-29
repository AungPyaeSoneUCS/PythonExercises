value = input("Enter anything: ")
print("You entered:", value)
print("Type before conversion:", type(value).__name__)
try:
    print("Integer conversion:", int(value))
except ValueError:
    print("Cannot convert to integer")
