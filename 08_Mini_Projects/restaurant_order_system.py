menu = {"pizza": 10, "burger": 8, "salad": 6, "drink": 2}
order = []
while True:
    item = input("Enter menu item (or 'done'): ").lower()
    if item == "done":
        break
    if item in menu:
        order.append(item)
    else:
        print("Not on menu")
print("Order:", order)
print("Total:", sum(menu[item] for item in order))
