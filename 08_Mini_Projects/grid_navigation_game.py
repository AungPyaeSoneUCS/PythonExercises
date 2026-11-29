row, col = 0, 0
for _ in range(5):
    direction = input("Move (up/down/left/right): ").lower()
    if direction == "up":
        row -= 1
    elif direction == "down":
        row += 1
    elif direction == "left":
        col -= 1
    elif direction == "right":
        col += 1
    print("Position:", row, col)
