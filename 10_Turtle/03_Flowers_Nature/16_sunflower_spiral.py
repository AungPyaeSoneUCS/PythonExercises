from turtle import Turtle, Screen
import math

screen = Screen()
screen.title("Sunflower Spiral")
screen.setup(width=760, height=680)
screen.bgcolor("#edf7ed")

t = Turtle()
t.speed(0)
t.hideturtle()

for i in range(190):
    angle = i * 137.508
    radius = 2.8 * math.sqrt(i)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(10, "#7f5539" if i < 35 else "#ffd23f")

t.penup()
t.goto(0, -165)
t.pendown()
t.pensize(14)
t.pencolor("#3d7b3f")
t.setheading(-90)
t.forward(190)

screen.mainloop()
