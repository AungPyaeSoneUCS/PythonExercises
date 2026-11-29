from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Art Fractal Tree")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


height = int(130)
t = Turtle()
t.speed(0)
def branch(length):
    if length < 10:
        return
    t.forward(length); t.left(30); branch(length * 0.7)
    t.right(60); branch(length * 0.7); t.left(30); t.backward(length)
branch(height)
# Drawing window stays open until you close it.
Screen().mainloop()
