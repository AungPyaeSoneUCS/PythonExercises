board = [" " for _ in range(9)]
def show():
    print(board[0], board[1], board[2])
    print(board[3], board[4], board[5])
    print(board[6], board[7], board[8])

def winner(mark):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(board[a] == board[b] == board[c] == mark for a, b, c in lines)

for turn in range(9):
    show()
    mark = "X" if turn % 2 == 0 else "O"
    position = int(input("Enter position 1-9: ")) - 1
    if 0 <= position < 9 and board[position] == " ":
        board[position] = mark
        if winner(mark):
            show()
            print(mark, "wins!")
            break
    else:
        print("Invalid move")
else:
    show()
    print("Draw")
