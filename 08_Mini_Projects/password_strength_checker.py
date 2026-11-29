password = input("Enter a password: ")
score = sum([len(password) >= 8, any(ch.isdigit() for ch in password),
             any(ch.isupper() for ch in password), any(ch in "!@#$" for ch in password)])
print("Strength:", ["weak", "fair", "good", "strong"][min(score, 3)])
