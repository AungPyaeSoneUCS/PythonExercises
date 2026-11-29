from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Rainbow Lines")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(160)
t = Turtle()
t.pensize(6)
for colour in ("red", "yellow", "green", "cyan", "blue", "magenta"):
    t.color(colour)
    t.forward(length)
    t.left(60)
# Drawing window stays open until you close it.
Screen().mainloop()
