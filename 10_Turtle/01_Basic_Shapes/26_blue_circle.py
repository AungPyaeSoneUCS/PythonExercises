import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Blue Circle")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
t.color("blue")
t.pensize(3)
t.circle(100)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
