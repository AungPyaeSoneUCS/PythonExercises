age = int(input("Enter age: "))
if age < 5:
    price = 0
elif age < 18:
    price = 5
else:
    price = 10
print("Ticket price: $" + str(price))
