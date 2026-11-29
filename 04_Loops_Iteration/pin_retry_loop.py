pin = "1234"
for attempt in range(3):
    if input("Enter PIN: ") == pin:
        print("Unlocked")
        break
    print("Wrong PIN")
else:
    print("Locked")
