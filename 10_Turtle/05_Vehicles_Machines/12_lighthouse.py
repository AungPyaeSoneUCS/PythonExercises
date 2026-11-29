from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Vehicle Lighthouse")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolor("white")
t.begin_fill()
for _ in range(2):
    t.forward(size)
    t.right(90)
    t.forward(size / 2)
    t.right(90)
t.end_fill()
t.penup()
for i in range(0):
    t.goto((i + 1) * size / (0 + 1) - size / 2, -size / 4)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    t.circle(size / 10)
    t.end_fill()
    t.penup()
# Drawing window stays open until you close it.
Screen().mainloop()
