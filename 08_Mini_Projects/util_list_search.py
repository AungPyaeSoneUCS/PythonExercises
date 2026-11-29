items = input("Enter items separated by spaces: ").split()
target = input("Enter item to find: ")
print("Found at index:", items.index(target) if target in items else -1)
