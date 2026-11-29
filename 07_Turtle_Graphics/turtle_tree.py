from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Tree")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(110)
t = Turtle()
t.left(90)
def branch(size):
    if size < 20:
        return
    t.forward(size)
    t.right(30)
    branch(size * 0.7)
    t.left(60)
    branch(size * 0.7)
    t.right(30)
    t.backward(size)
branch(length)
# Drawing window stays open until you close it.
Screen().mainloop()
