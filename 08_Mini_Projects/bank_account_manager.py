balance = 0
while True:
    print("1. Deposit  2. Withdraw  3. Balance  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        balance += float(input("Enter amount: "))
    elif choice == "2":
        amount = float(input("Enter amount: "))
        balance -= amount if amount <= balance else 0
    elif choice == "3":
        print("Balance:", round(balance, 2))
    elif choice == "4":
        break
