numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Positive/negative counts:", (sum(1 for n in numbers if n > 0), sum(1 for n in numbers if n < 0)))
