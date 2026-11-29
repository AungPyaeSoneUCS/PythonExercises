import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Rainbow Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(0)
t.width(2)

colors = ["red","orange","yellow","green","blue","purple"]

for i in range(360):
    t.color(colors[i % 6])
    t.forward(i * 0.6)
    t.left(59)

# Drawing window stays open until you close it.
turtle.done()
