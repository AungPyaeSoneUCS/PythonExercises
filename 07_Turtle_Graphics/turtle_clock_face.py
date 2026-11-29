from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Clock Face")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(100)
t = Turtle()
t.circle(radius)
for hour in range(12):
    t.forward(radius)
    t.dot(6)
    t.backward(radius)
    t.right(30)
# Drawing window stays open until you close it.
Screen().mainloop()
