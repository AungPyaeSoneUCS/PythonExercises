text = input("Enter text: ").lower().replace(" ", "")
print("Palindrome:", text == text[::-1])
