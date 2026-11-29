import random
player = random.randint(1, 6)
computer = random.randint(1, 6)
print("You rolled", player, "computer rolled", computer)
print("Win" if player > computer else "Lose" if player < computer else "Draw")
