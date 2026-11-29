from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Rainbow")
_screen.setup(width=760, height=680)
_screen.bgcolor("#e9f5ff")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(24)
t.penup()
t.goto(-270, -170)
t.setheading(90)
t.pendown()

# Draw concentric semicircles from the outside in.
colours = ("#ef476f", "#f97316", "#ffd166", "#06d6a0", "#118ab2", "#6a4c93")
radius = 270
for colour in colours:
    t.penup()
    t.goto(-radius, -170)
    t.setheading(0)
    t.pendown()
    t.pencolor(colour)
    t.circle(radius, 180)
    radius -= 24

# Soft clouds at both ends.
t.pensize(2)
t.pencolor("#ffffff")
t.fillcolor("#ffffff")
for cx, cy in ((-270, -170), (270, -170)):
    t.penup()
    t.goto(cx - 55, cy)
    t.pendown()
    t.begin_fill()
    t.circle(45)
    t.circle(45)
    t.end_fill()

# Drawing window stays open until you close it.
Screen().mainloop()
