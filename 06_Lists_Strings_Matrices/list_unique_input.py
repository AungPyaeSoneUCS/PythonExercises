items = input("Enter values separated by spaces: ").split()
unique = list(dict.fromkeys(items))
print("Unique:", unique)
