amount = float(input("Enter purchase amount: "))
if amount >= 100:
    discount = 0.2
elif amount >= 50:
    discount = 0.1
else:
    discount = 0
print("Final amount:", amount - amount * discount)
