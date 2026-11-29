import random
choice = input("Enter rock/paper/scissors: ").lower()
computer = random.choice(["rock", "paper", "scissors"])
print("Computer chose:", computer)
if choice == computer:
    print("Draw")
elif (choice == "rock" and computer == "scissors") or (choice == "paper" and computer == "rock") or (choice == "scissors" and computer == "paper"):
    print("You win")
else:
    print("You lose")
