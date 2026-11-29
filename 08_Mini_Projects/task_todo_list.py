tasks = []
while True:
    print("\n1. Add task  2. View tasks  3. Remove task  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        tasks.append(input("Enter task: "))
    elif choice == "2":
        print(tasks if tasks else "No tasks")
    elif choice == "3":
        task = input("Enter task to remove: ")
        if task in tasks:
            tasks.remove(task)
    elif choice == "4":
        break
    else:
        print("Invalid choice")
