from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Star Input")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(150)
colour = "#ffb703"
t = Turtle()
t.color(colour)
for _ in range(5):
    t.forward(size)
    t.right(144)
# Drawing window stays open until you close it.
Screen().mainloop()
