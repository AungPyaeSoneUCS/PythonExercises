total = 0
while True:
    food = input("Enter food (or 'done'): ")
    if food.lower() == "done":
        break
    total += int(input("Enter calories: "))
print("Total calories:", total)
