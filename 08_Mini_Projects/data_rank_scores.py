numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Ranked scores:", sorted(numbers, reverse=True))
