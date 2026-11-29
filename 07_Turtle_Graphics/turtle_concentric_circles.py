from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Concentric Circles")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(30)
t = Turtle()
for r in range(radius, radius + 80, 20):
    t.circle(r)
# Drawing window stays open until you close it.
Screen().mainloop()
