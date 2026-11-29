import random
lucky = random.randint(1, 10)
guess = int(input("Enter a number 1-10: "))
print("You win!" if guess == lucky else "The number was " + str(lucky))
