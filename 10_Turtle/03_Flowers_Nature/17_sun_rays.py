from turtle import Turtle, Screen
import math

screen = Screen()
screen.title("Sun Rays Pattern")
screen.setup(width=760, height=680)
screen.bgcolor("#fff8dc")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(5)
t.pencolor("#f97316")

for i in range(16):
    angle = math.radians(i * 22.5)
    t.penup()
    t.goto(105 * math.cos(angle), 105 * math.sin(angle))
    t.setheading(math.degrees(angle))
    t.pendown()
    t.forward(75)

t.penup()
t.goto(0, -95)
t.pendown()
t.pencolor("#fb8500")
t.fillcolor("#ffcc33")
t.begin_fill()
t.circle(95)
t.end_fill()

screen.mainloop()
