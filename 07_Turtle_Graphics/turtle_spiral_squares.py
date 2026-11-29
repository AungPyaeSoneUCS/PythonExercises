from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Spiral Squares")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


start = int(40)
t = Turtle()
for size in range(start, start + 60, 10):
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.left(15)
# Drawing window stays open until you close it.
Screen().mainloop()
