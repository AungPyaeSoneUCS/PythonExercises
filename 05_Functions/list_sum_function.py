def total(values):
    return sum(values)

items = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Total:", total(items))
