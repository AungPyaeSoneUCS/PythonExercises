from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Rectangle Input")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


width = int(140)
height = int(100)
t = Turtle()
for distance in (width, height, width, height):
    t.forward(distance)
    t.left(90)
# Drawing window stays open until you close it.
Screen().mainloop()
