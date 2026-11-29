phone = input("Enter phone number: ")
print("Valid:" if phone.replace(" ", "").isdigit() and len(phone) >= 8 else "Invalid")
