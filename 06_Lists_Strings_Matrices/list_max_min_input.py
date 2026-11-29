items = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
if items:
    print("Max:", max(items))
    print("Min:", min(items))
