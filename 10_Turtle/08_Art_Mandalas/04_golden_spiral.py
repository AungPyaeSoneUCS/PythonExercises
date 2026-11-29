from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Art Golden Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(30)
t = Turtle()
t.speed(0)
for i in range(60):
    t.forward(size * (1.618 ** (i / 20)) / 10)
    t.right(10)
# Drawing window stays open until you close it.
Screen().mainloop()
