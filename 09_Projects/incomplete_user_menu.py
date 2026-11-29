def newUser=()
print ( "1. Register as a new user")
print ("2.Log in")
print ("3. Change your password")
print ("4.Exit")
choice = int(input("Please select a menu option."))
if choice == 1:
    newUser()
elif choice == 2:
    login()
elif choice == 3:
    changePassword()
elif choice == 4:
    exit()
else:
    print("Incorrect option. Try again.")