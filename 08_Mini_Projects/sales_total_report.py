sales = []
while True:
    item = input("Enter item (or 'done'): ")
    if item.lower() == "done":
        break
    sales.append((item, float(input("Enter sale amount: "))))
for item, amount in sales:
    print(item, amount)
print("Total sales:", sum(amount for _, amount in sales))
