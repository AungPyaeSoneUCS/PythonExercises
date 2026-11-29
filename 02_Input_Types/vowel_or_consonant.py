letter = input("Enter one letter: ").lower()
if len(letter) == 1 and letter.isalpha():
    print("Vowel" if letter in "aeiou" else "Consonant")
else:
    print("Please enter exactly one letter")
