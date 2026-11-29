import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Concentric Circle Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t = turtle.Turtle()
t.speed(0)
turtle.delay(400)

for i in range(80):
    t.circle(i)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
