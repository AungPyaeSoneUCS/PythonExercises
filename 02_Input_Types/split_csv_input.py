items = input("Enter comma-separated values: ")
values = [item.strip() for item in items.split(",") if item.strip()]
print("Items:", values)
