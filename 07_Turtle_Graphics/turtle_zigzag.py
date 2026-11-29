from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Zigzag")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


step = int(25)
lines = int(18)
t = Turtle()
for i in range(lines):
    t.forward(step)
    t.left(90 if i % 2 == 0 else -90)
# Drawing window stays open until you close it.
Screen().mainloop()
