from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Daisy")
_screen.setup(width=760, height=680)
_screen.bgcolor("#eaf7e7")

t = Turtle()
t.speed(0)
t.hideturtle()

# Stem
t.penup()
t.goto(0, -70)
t.setheading(-90)
t.pendown()
t.pensize(14)
t.pencolor("#3d7b3f")
t.forward(180)

# Leaves
t.pensize(2)
t.pencolor("#2f6b48")
t.fillcolor("#62a95a")
for side in (-1, 1):
    t.penup()
    t.goto(0, -180)
    t.setheading(side * 35)
    t.pendown()
    t.begin_fill()
    t.circle(side * 85, 70)
    t.circle(side * 25, 110)
    t.circle(side * 85, 70)
    t.end_fill()

# White petals
t.pencolor("#d9e0ea")
t.fillcolor("#fffdf4")
for _ in range(12):
    t.penup()
    t.goto(0, 20)
    t.setheading(_ * 30)
    t.pendown()
    t.begin_fill()
    t.circle(100, 45)
    t.left(90)
    t.circle(100, 45)
    t.left(90)
    t.circle(100, 45)
    t.left(90)
    t.circle(100, 45)
    t.end_fill()

# Yellow center
t.penup()
t.goto(0, -55)
t.setheading(0)
t.pendown()
t.pencolor("#e9a820")
t.fillcolor("#ffcf33")
t.begin_fill()
t.circle(75)
t.end_fill()

# Drawing window stays open until you close it.
Screen().mainloop()
