import random
position = 0
treasure = random.randint(1, 10)
for step in range(10):
    move = input("Move left or right: ").lower()
    position += -1 if move == "left" else 1
    print("Position:", position)
    if position == treasure:
        print("Treasure found!")
        break
else:
    print("Treasure was at", treasure)
