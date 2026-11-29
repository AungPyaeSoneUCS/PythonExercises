email = input("Enter email: ")
print("Valid format:" if "@" in email and "." in email.split("@")[-1] else "Invalid format")
