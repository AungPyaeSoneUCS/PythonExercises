import random
def draw():
    return random.randint(1, 11)
player = draw() + draw()
dealer = draw() + draw()
print("Your hand:", player)
while player < 21 and input("Hit? (y/n): ").lower() == "y":
    player += draw()
    print("Your hand:", player)
while dealer < 17:
    dealer += draw()
print("Dealer hand:", dealer)
if player > 21:
    print("You bust")
elif dealer > 21 or player > dealer:
    print("You win")
elif player == dealer:
    print("Draw")
else:
    print("You lose")
