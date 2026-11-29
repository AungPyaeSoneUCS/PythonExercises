from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Checkerboard")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


square = int(70)
t = Turtle()
t.speed(0)
t.penup()
t.goto(-square, 0)
for row in range(2):
    for col in range(2):
        if (row + col) % 2 == 0:
            t.color("black")
            t.begin_fill()
            for _ in range(4):
                t.forward(square)
                t.left(90)
            t.end_fill()
        t.forward(square)
    t.goto(-square, -(row + 1) * square)
# Drawing window stays open until you close it.
Screen().mainloop()
