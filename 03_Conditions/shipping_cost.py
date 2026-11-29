weight = float(input("Enter package weight in kg: "))
if weight <= 1:
    cost = 5
elif weight <= 5:
    cost = 10
else:
    cost = 20
print("Shipping cost: $" + str(cost))
