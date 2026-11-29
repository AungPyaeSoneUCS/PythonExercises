from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Protractor")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


radius = int(90)
t = Turtle()
t.speed(0)
t.circle(radius, 180)
for angle in range(0, 181, 30):
    t.setheading(angle); t.forward(radius); t.backward(radius)
# Drawing window stays open until you close it.
Screen().mainloop()
