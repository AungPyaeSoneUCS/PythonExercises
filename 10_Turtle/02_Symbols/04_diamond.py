from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Symbol Diamond")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolor(colour)
t.begin_fill()
t.left(45)
for _ in range(4):
    t.forward(size)
    t.left(90)
t.end_fill()
# Drawing window stays open until you close it.
Screen().mainloop()
