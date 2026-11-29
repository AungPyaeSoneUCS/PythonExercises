from turtle import Turtle, Screen

screen = Screen()
screen.title("Purple Pink Flower")
screen.setup(width=760, height=680)
screen.bgcolor("#f7efff")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)
t.pencolor("#5a189a")
t.fillcolor("#ef77b8")

for angle in range(0, 360, 30):
    t.penup()
    t.goto(0, 0)
    t.setheading(angle)
    t.pendown()
    t.begin_fill()
    t.circle(125, 60)
    t.left(120)
    t.circle(125, 60)
    t.end_fill()

t.penup()
t.goto(0, -55)
t.pendown()
t.pencolor("#8b5cf6")
t.fillcolor("#c77dff")
t.begin_fill()
t.circle(55)
t.end_fill()

screen.mainloop()
