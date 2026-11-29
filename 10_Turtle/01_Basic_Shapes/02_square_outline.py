import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Square Outline")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
turtle.delay(200)
for i in range(4):
    t.forward(100)
    t.right(90)


try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
