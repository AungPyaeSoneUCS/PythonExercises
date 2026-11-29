word = input("Enter a word: ").lower().replace(" ", "")
print("Palindrome:", word == word[::-1])
