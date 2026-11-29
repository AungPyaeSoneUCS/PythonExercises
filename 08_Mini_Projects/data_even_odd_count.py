numbers = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Even/odd counts:", (sum(1 for n in numbers if n % 2 == 0), sum(1 for n in numbers if n % 2 != 0)))
