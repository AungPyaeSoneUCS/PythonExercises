import random
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
count = int(input("How many cards to draw? "))
for _ in range(count):
    print(random.choice(ranks), "of", random.choice(suits))
