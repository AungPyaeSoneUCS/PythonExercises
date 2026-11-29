import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Blue Spiral Pattern")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
t.speed(0)
t.color("blue")
t.forward(30)
for i in range(360):
    t.forward(100)
    t.left(90)
    t.left(5)
t.forward(53)
t.left(90)
t.forward(42)
for i in range(100):
    t.forward(50)
    t.right(180)
    t.forward(50)
    t.left(25)


try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
