def largest(values):
    return max(values) if values else None

items = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Largest:", largest(items))
