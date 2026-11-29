import random
items = input("Enter items separated by spaces: ").split()
count = int(input("How many to pick? "))
print("Sample:", random.sample(items, min(count, len(items))))
