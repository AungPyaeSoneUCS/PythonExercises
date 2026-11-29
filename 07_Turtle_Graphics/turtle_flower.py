from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Flower")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


petals = int(10)
radius = int(70)
t = Turtle()
t.color("pink")
for _ in range(petals):
    t.circle(radius, 60)
    t.left(360 / petals)
# Drawing window stays open until you close it.
Screen().mainloop()
