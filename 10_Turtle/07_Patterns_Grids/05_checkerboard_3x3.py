from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Checkerboard 3X3")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


cell = int(60)
t = Turtle()
t.speed(0)
t.penup()
for r in range(3):
    for c in range(3):
        x = (c - 3 / 2) * cell
        y = (r - 3 / 2) * cell
        t.goto(x, y)
        t.setheading(0)
        t.pendown()
        if (r + c) % 2 == 0:
            t.fillcolor("black")
            t.begin_fill()
        for _ in range(4):
            t.forward(cell)
            t.left(90)
        if (r + c) % 2 == 0:
            t.end_fill()
        t.penup()
# Drawing window stays open until you close it.
Screen().mainloop()
