nights = []
while True:
    hours = input("Enter hours slept (or 'done'): ")
    if hours.lower() == "done":
        break
    nights.append(float(hours))
print("Average sleep:", sum(nights) / len(nights) if nights else 0)
