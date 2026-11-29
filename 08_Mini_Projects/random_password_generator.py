import random
import string
length = int(input("Enter password length: "))
chars = string.ascii_letters + string.digits + "!@#$"
print("Password:", "".join(random.choice(chars) for _ in range(length)))
