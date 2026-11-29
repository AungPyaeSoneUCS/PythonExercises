fixed = float(input("Enter fixed cost: "))
margin = float(input("Enter margin per unit: "))
print("Break-even units:", fixed / margin if margin else 0)
