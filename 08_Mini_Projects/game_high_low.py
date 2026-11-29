import random
score = 0
card = random.randint(1, 13)
for _ in range(3):
    guess = input("Higher or lower than " + str(card) + "? ").lower()
    new = random.randint(1, 13)
    if (guess == "higher" and new > card) or (guess == "lower" and new < card):
        score += 1
    card = new
print("Score:", score)
