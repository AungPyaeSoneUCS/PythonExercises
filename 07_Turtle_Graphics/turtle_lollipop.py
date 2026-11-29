from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Lollipop")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


stick = int(100)
radius = int(80)
t = Turtle()
t.right(90)
t.forward(stick)
t.left(90)
t.color("red")
t.circle(radius)
# Drawing window stays open until you close it.
Screen().mainloop()
