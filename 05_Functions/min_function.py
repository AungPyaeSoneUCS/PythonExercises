def minimum(numbers):
    return min(numbers)

values = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Smallest:", minimum(values))
