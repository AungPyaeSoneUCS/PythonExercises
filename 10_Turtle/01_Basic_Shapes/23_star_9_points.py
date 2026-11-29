from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Star 09 Point")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(150)
colour = "#ffb703"
t = Turtle()
t.speed(0)
t.color(colour)
for _ in range(9):
    t.forward(size)
    t.right(160.0)
# Drawing window stays open until you close it.
Screen().mainloop()
