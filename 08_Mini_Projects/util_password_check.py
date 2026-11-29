password = input("Enter password: ")
print("Strong:" if len(password) >= 8 and any(ch.isdigit() for ch in password) else "Weak")
