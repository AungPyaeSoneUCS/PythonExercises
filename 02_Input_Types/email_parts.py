email = input("Enter an email address: ")
if "@" in email:
    user, domain = email.split("@", 1)
    print("User:", user)
    print("Domain:", domain)
else:
    print("Invalid email address")
