tasks = []
while True:
    print("1 Add 2 Show 3 Exit")
    choice = input("Choose: ")
    if choice == "1":
        tasks.append(input("Task: "))
    elif choice == "2":
        print(tasks)
    elif choice == "3":
        break
