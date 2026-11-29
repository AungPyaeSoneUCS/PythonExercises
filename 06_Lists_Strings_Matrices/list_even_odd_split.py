items = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Even:", [n for n in items if n % 2 == 0])
print("Odd:", [n for n in items if n % 2 != 0])
