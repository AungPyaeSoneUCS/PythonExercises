import random
items = input("Enter items separated by commas: ").split(",")
print("Picked:", random.choice([x.strip() for x in items if x.strip()]))
