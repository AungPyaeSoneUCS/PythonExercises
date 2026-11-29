from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Arrow")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(120)
t = Turtle()
t.forward(length)
t.left(150)
t.forward(length / 3)
t.backward(length / 3)
t.right(150)
# Drawing window stays open until you close it.
Screen().mainloop()
