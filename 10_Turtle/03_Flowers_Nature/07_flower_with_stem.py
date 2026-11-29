from turtle import Turtle, Screen

screen = Screen()
screen.title("Flower With Stem")
screen.setup(width=760, height=680)
screen.bgcolor("#f5f9f0")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)

# Stem and leaves
t.penup()
t.goto(0, 25)
t.setheading(-90)
t.pendown()
t.pensize(14)
t.pencolor("#3d7b3f")
t.forward(260)

t.pensize(2)
t.pencolor("#2f6b48")
t.fillcolor("#63a94f")
for side in (-1, 1):
    t.penup()
    t.goto(0, -155)
    t.setheading(side * 35)
    t.pendown()
    t.begin_fill()
    t.circle(side * 95, 70)
    t.circle(side * 25, 110)
    t.circle(side * 95, 70)
    t.end_fill()

# Filled petals
t.pencolor("#c9184a")
t.fillcolor("#ff5d8f")
for angle in range(0, 360, 45):
    t.penup()
    t.goto(0, 35)
    t.setheading(angle)
    t.pendown()
    t.begin_fill()
    t.circle(115, 55)
    t.left(110)
    t.circle(115, 55)
    t.end_fill()

t.penup()
t.goto(0, -40)
t.pendown()
t.pencolor("#e39a20")
t.fillcolor("#ffd166")
t.begin_fill()
t.circle(75)
t.end_fill()

screen.mainloop()
