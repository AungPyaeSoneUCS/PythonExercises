from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Art Rose Curve")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
t = Turtle()
t.speed(0)
for i in range(180):
    t.circle(size / 2, 5)
    t.left(2)
# Drawing window stays open until you close it.
Screen().mainloop()
