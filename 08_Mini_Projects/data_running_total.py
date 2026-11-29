numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Running total:", list(__import__('itertools').accumulate(numbers)))
