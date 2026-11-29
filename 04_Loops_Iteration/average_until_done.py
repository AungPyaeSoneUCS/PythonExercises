numbers = []
while True:
    value = input("Enter a number or 'done': ")
    if value.lower() == "done":
        break
    numbers.append(float(value))
print("Average:", sum(numbers) / len(numbers) if numbers else 0)
