p = float(input("Enter principal: "))
r = float(input("Enter rate percent: "))
t = float(input("Enter years: "))
print("Interest:", p * (1 + r / 100) ** t - p)
