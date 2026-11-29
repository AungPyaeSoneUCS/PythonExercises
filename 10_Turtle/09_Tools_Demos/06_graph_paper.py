from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Graph Paper")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


cell = int(60)
t = Turtle()
t.speed(0)
for i in range(-5, 6):
    t.penup(); t.goto(i * cell, -5 * cell); t.pendown(); t.goto(i * cell, 5 * cell)
    t.penup(); t.goto(-5 * cell, i * cell); t.pendown(); t.goto(5 * cell, i * cell)
# Drawing window stays open until you close it.
Screen().mainloop()
