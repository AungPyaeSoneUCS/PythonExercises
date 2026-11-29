from turtle import Turtle, Screen

screen = Screen()
screen.title("Nature Rose")
screen.setup(width=760, height=680)
screen.bgcolor("#f7edf2")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)
t.pencolor("#7f1734")
t.fillcolor("#d62828")

for angle in range(0, 360, 30):
    t.penup()
    t.goto(0, 0)
    t.setheading(angle)
    t.pendown()
    t.begin_fill()
    t.circle(155, 55)
    t.left(125)
    t.circle(155, 55)
    t.end_fill()

t.penup()
t.goto(0, -45)
t.pendown()
t.pencolor("#a4133c")
t.fillcolor("#ff4d6d")
t.begin_fill()
t.circle(45)
t.end_fill()

screen.mainloop()
