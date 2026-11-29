numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Distribution:", {g: sum(1 for n in numbers if n >= g and n < g + 10) for g in range(0, 100, 10)})
