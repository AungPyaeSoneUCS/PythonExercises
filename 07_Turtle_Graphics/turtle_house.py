from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle House")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


side = int(140)
t = Turtle()
for _ in range(4):
    t.forward(side)
    t.left(90)
t.left(90)
for _ in range(3):
    t.forward(side)
    t.left(120)
# Drawing window stays open until you close it.
Screen().mainloop()
