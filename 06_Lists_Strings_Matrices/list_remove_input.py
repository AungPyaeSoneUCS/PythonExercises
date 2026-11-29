items = input("Enter values separated by spaces: ").split()
target = input("Enter value to remove: ")
if target in items:
    items.remove(target)
print("Updated list:", items)
