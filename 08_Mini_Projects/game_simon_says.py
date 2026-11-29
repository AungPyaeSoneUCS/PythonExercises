moves = ["clap", "jump", "spin", "stomp"]
sequence = moves[:3]
for move in sequence:
    guess = input("Simon says: " + move + ". Type it back: ")
    if guess.lower() != move:
        print("You lose")
        break
else:
    print("You win!")
