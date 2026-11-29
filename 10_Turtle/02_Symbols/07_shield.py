from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Symbol Shield")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolour = t.fillcolor(colour)
t.begin_fill()
t.forward(size)
t.left(120)
t.forward(size)
t.left(120)
t.forward(size)
t.end_fill()
# Drawing window stays open until you close it.
Screen().mainloop()
