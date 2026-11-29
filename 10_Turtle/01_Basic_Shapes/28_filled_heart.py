import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Filled Heart")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(2)
t.color("red","pink")

t.begin_fill()
t.left(140)
t.forward(180)
t.circle(-90,200)
t.left(120)
t.circle(-90,200)
t.forward(180)
t.end_fill()

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
