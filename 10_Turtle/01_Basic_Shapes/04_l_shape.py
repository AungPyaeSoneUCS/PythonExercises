import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("L Shape")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()

t.forward(100)   # move forward
t.left(90)       # turn left 90 degrees
t.forward(100)

# Drawing window stays open until you close it.
turtle.done()
