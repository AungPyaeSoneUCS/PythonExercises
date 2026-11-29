from turtle import Turtle, Screen

screen = Screen()
screen.title("Nature Sunflower")
screen.setup(width=760, height=680)
screen.bgcolor("#edf7ed")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)
t.pencolor("#b26a00")
t.fillcolor("#ffd23f")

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
t.goto(0, -70)
t.pendown()
t.pencolor("#5b3a29")
t.fillcolor("#7f5539")
t.begin_fill()
t.circle(70)
t.end_fill()

screen.mainloop()
