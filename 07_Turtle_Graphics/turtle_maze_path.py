from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Maze Path")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


step = int(25)
t = Turtle()
for move in (1, 1, 0, 1, 0, 1):
    t.forward(step)
    if move:
        t.right(90)
    else:
        t.left(90)
# Drawing window stays open until you close it.
Screen().mainloop()
