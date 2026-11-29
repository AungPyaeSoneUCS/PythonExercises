expenses = []
while True:
    item = input("Enter expense name (or 'done'): ")
    if item.lower() == "done":
        break
    amount = float(input("Enter amount: "))
    expenses.append((item, amount))
print("Expenses:", expenses)
print("Total:", sum(amount for _, amount in expenses))
