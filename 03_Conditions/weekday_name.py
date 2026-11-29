day = int(input("Enter day number (1-7): "))
names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print(names[day - 1] if 1 <= day <= 7 else "Invalid day number")
