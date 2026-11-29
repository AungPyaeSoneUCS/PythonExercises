amounts = []
while True:
    value = input("Enter expense or done: ")
    if value.lower() == "done":
        break
    amounts.append(float(value))
print("Expenses:", amounts, "Total:", sum(amounts))
