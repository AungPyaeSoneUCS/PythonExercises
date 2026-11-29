def showBalance():
    print((f"Your Balance is ${balance:.2f}"))

def deposit():
    amount=float(input("Enter amount to be deposited"))
     
    if amount <0 :
        print("Amount should be greater than 0")
        return 0
    else: return amount
         
     
def withdraw():
    amount=float(input("Enter amount to withdraw"))
    
    if amount > balance :
        print("Insufficient Funds")
        return 0
    elif amount <0 :
        print("Amount should be greater than 0")
        return 0
    else: return amount
is_running=True
balance=0

while is_running:
    

 print("Banking_System")
 print("1.Show Balance")
 print("2.Check Deposit")
 print("3.Withdraw")
 print("4.Exit")
 
 choice=int(input("Enter your choice(1-4)"))
 
 if choice==1:
     showBalance()
 elif choice==2:
    balance+=deposit()
 elif choice==3:
    balance-=withdraw()
 elif choice==4:
     is_running=False
 
 else:print("This is not a valid choice ")
 
 print("Havr a nice day")
 
 
