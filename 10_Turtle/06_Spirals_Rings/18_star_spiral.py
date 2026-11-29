import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Star Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t = turtle.Turtle()
t.speed(0)

for i in range(50):
    t.forward(i*4)
    t.right(144)

# Drawing window stays open until you close it.
turtle.done()
