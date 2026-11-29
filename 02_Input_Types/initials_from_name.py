name = input("Enter your full name: ")
initials = "".join(part[0].upper() for part in name.split() if part)
print("Initials:", initials)
