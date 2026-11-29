def full_name(first, last):
    return first.strip().title() + " " + last.strip().title()

first = input("Enter first name: ")
last = input("Enter last name: ")
print("Full name:", full_name(first, last))
