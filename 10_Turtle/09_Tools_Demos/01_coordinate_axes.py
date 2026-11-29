from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Coordinate Axes")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(300)
t = Turtle()
t.speed(0)
t.goto(-size / 2, 0); t.goto(size / 2, 0)
t.penup(); t.goto(0, -size / 2); t.pendown(); t.goto(0, size / 2)
# Drawing window stays open until you close it.
Screen().mainloop()
