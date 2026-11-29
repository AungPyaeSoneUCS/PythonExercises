items = input("Enter items separated by spaces: ").split()
print("Duplicates:", [x for x in set(items) if items.count(x) > 1])
