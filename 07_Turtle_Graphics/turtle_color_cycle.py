from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Color Cycle")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(160)
t = Turtle()
for colour in ("red", "orange", "yellow", "green", "blue"):
    t.color(colour)
    t.forward(size)
    t.left(72)
# Drawing window stays open until you close it.
Screen().mainloop()
