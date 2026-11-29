balance = 100
pin = "1234"
if input("Enter PIN: ") != pin:
    print("Wrong PIN")
else:
    amount = int(input("Enter withdrawal amount: "))
    if amount > balance:
        print("Insufficient funds")
    else:
        balance -= amount
        print("Remaining balance:", balance)
