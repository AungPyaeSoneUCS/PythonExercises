from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Symbol Heart")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolor("pink")
t.begin_fill()
t.left(140)
t.forward(size)
t.circle(-size / 2, 200)
t.left(120)
t.circle(-size / 2, 200)
t.forward(size)
t.end_fill()
# Drawing window stays open until you close it.
Screen().mainloop()
