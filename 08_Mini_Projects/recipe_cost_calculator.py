total = 0
while True:
    ingredient = input("Enter ingredient (or 'done'): ")
    if ingredient.lower() == "done":
        break
    total += float(input("Enter cost: "))
servings = int(input("Enter number of servings: "))
print("Total cost:", total)
print("Cost per serving:", round(total / servings, 2) if servings else 0)
