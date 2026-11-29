from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Polygon 14 Tetradecagon")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(100)
colour = "#7b2cbf"
t = Turtle()
t.speed(3)
t.pensize(2)
t.color(colour)
for _ in range(14):
    t.forward(size)
    t.left(360 / 14)
# Drawing window stays open until you close it.
Screen().mainloop()
