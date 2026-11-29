contacts = {}
while True:
    name = input("Enter name (or 'done'): ")
    if name.lower() == "done":
        break
    contacts[name] = input("Enter phone: ")
for name, phone in contacts.items():
    print(name, phone)
