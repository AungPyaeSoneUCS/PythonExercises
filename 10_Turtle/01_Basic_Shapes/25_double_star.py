import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Double Star")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
for i in range(5):
    t.forward(150)
    t.right(144)

t.penup()
t.goto(10,0)
t.pendown()
for i in range(5):
    t.forward(150)
    t.right(144)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
