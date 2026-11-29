from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Dot Grid")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


spacing = int(35)
t = Turtle()
for row in range(3):
    for col in range(3):
        t.dot(10)
        t.forward(spacing)
    t.backward(spacing * 3)
    t.left(90)
    t.forward(spacing)
    t.right(90)
# Drawing window stays open until you close it.
Screen().mainloop()
