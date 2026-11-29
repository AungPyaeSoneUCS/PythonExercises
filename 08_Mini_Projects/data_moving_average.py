numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Moving averages:", [sum(numbers[i:i+3]) / 3 for i in range(len(numbers) - 2)])
