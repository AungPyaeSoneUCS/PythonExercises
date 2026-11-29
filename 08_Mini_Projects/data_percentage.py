numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Percentages:", [n / sum(numbers) * 100 for n in numbers] if sum(numbers) else [])
