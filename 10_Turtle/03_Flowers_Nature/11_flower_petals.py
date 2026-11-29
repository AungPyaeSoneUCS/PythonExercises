from turtle import Turtle, Screen

screen = Screen()
screen.title("Nature Flower Petals")
screen.setup(width=760, height=680)
screen.bgcolor("#fff0f6")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)
t.pencolor("#9d174d")
t.fillcolor("#ff85b3")

for angle in range(0, 360, 45):
    t.penup()
    t.goto(0, 0)
    t.setheading(angle)
    t.pendown()
    t.begin_fill()
    t.circle(130, 60)
    t.left(120)
    t.circle(130, 60)
    t.end_fill()

t.penup()
t.goto(0, -55)
t.pendown()
t.pencolor("#c58b00")
t.fillcolor("#ffe066")
t.begin_fill()
t.circle(55)
t.end_fill()

screen.mainloop()
