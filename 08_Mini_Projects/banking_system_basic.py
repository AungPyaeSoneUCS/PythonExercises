def Checkbalance():
    print((f"Your Balance is${balance:.2f}"))

def Deposit():
    amount=float(input("Enter amount to be deposited"))

    if amount==0 :
        print("Amount should be greater than 0")
        return 0
    else: return amount

def Withdraw():
    amount=float(input("Enter amount to withdraw"))

    if amount>balance:
        print("Insufficient Funds")
        return 0
    elif amount==0:
        print("Amount should be greater than 0")
        return 0
    else: return amount

balance=0
is_running=True

while is_running:
    print("Banking System")
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")

    check=int(input("Enter your choice(1-4)"))

    if check==1:
        Checkbalance()
    elif check==2:
        balance+=Deposit()

    elif check==3:
       balance-= Withdraw()

    elif check==4:
        is_running=False
    
    else: print("Your choice is not valid")
    
print("Bye!Have a nice day")