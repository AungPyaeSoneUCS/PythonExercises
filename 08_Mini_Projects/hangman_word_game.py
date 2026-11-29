import random
word = random.choice(["python", "turtle", "project", "coding"])
guessed = []
for _ in range(6):
    display = "".join(ch if ch in guessed else "_" for ch in word)
    print("Word:", display)
    letter = input("Guess a letter: ").lower()
    guessed.append(letter)
    if all(ch in guessed for ch in word):
        print("You won! The word was", word)
        break
else:
    print("You lost. The word was", word)
