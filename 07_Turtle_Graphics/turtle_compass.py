from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Compass")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(110)
t = Turtle()
for direction in ("N", "E", "S", "W"):
    t.forward(length)
    t.stamp()
    t.backward(length)
    t.right(90)
# Drawing window stays open until you close it.
Screen().mainloop()
