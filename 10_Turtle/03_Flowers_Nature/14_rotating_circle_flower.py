from turtle import Turtle, Screen

screen = Screen()
screen.title("Rotating Circle Flower")
screen.setup(width=760, height=680)
screen.bgcolor("#f4efff")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)

for index, angle in enumerate(range(0, 360, 15)):
    t.penup()
    t.goto(0, 0)
    t.setheading(angle)
    t.pendown()
    t.pencolor("#7b2cbf")
    t.fillcolor("#c77dff" if index % 2 == 0 else "#9d4edd")
    t.begin_fill()
    t.circle(150)
    t.end_fill()

screen.mainloop()
