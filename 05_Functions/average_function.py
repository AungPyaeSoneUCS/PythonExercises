def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

values = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Average:", average(values))
