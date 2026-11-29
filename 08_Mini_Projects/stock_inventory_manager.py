stock = {}
while True:
    item = input("Enter item (or 'done'): ")
    if item.lower() == "done":
        break
    stock[item] = stock.get(item, 0) + int(input("Enter quantity: "))
print("Stock:", stock)
