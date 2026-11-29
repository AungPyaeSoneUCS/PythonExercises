secret = 7
while True:
    guess = int(input("Guess a number 1-10: "))
    if guess == secret:
        print("Correct!")
        break
    print("Too low" if guess < secret else "Too high")
