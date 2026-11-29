from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Coordinate Game")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


x = int(60)
y = int(80)
Screen().setup(400, 400)
t = Turtle()
t.goto(x, y)
t.dot(15, "red")
# Drawing window stays open until you close it.
Screen().mainloop()
