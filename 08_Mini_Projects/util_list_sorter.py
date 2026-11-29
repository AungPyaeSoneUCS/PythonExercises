items = input("Enter numbers separated by spaces: ").split()
print("Sorted:", sorted(float(x) for x in items))
