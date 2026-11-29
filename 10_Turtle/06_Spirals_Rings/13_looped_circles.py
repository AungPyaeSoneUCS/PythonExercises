from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Ring Looped Circles")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(90)
count = int(7)
t = Turtle()
t.speed(0)
for i in range(count):
    t.circle(radius, 180)
    t.left(90)
# Drawing window stays open until you close it.
Screen().mainloop()
