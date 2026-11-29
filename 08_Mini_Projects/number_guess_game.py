import random
secret = random.randint(1, 20)
for attempt in range(5):
    guess = int(input("Guess 1-20: "))
    if guess == secret:
        print("Correct! Attempts:", attempt + 1)
        break
    print("Too low" if guess < secret else "Too high")
else:
    print("The number was", secret)
