items = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Average:", sum(items) / len(items) if items else 0)
