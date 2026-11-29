numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Min/max indexes:", (numbers.index(min(numbers)), numbers.index(max(numbers))) if numbers else (0, 0))
