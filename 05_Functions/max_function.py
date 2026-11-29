def maximum(numbers):
    return max(numbers)

values = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Largest:", maximum(values))
