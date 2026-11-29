from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Ring Circle Fan")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(90)
count = int(8)
t = Turtle()
t.speed(0)
for i in range(count):
    t.circle(radius)
    t.left(360 / count)
# Drawing window stays open until you close it.
Screen().mainloop()
