import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Blue Angular Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(0)

for i in range(200):
    t.color("blue")
    t.forward(i)
    t.left(91)

# Drawing window stays open until you close it.
turtle.done()
