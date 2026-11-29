from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Circle Radius")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(90)
colour = "#4cc9f0"
t = Turtle()
t.color(colour)
t.circle(radius)
# Drawing window stays open until you close it.
Screen().mainloop()
