from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Grid")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(200)
t = Turtle()
t.speed(0)
for i in range(5):
    t.forward(size)
    t.right(90)
    t.forward(size)
    t.left(90)
    t.backward(size)
    t.right(90)
    t.forward(size / 5)
    t.left(90)
# Drawing window stays open until you close it.
Screen().mainloop()
