import random
a = input("Enter rock/paper/scissors: ").lower()
b = random.choice(["rock", "paper", "scissors"])
print("Computer:", b)
print("Win" if (a == "rock" and b == "scissors") or (a == "paper" and b == "rock") or (a == "scissors" and b == "paper") else "Lose or draw")
