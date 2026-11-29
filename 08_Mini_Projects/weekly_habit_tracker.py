habits = []
for day in range(7):
    habits.append(input("Did you practise today? (yes/no): ").lower() == "yes")
print("Days completed:", sum(habits), "out of 7")
