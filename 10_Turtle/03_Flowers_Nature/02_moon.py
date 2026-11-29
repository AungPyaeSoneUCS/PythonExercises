from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Moon")
_screen.setup(width=760, height=680)
_screen.bgcolor("#081229")

t = Turtle()
t.speed(0)
t.hideturtle()

# Small stars
t.pencolor("#ffffff")
t.fillcolor("#ffffff")
for x, y, size in [
    (-250, 220, 4), (-180, 110, 3), (-300, -40, 5),
    (260, 210, 3), (220, 90, 4), (300, -80, 3),
    (-260, -180, 3), (150, -220, 4), (280, -240, 3),
]:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    t.circle(size)
    t.end_fill()

# Crescent moon
radius = 125
t.penup()
t.goto(-20, -radius)
t.setheading(0)
t.pendown()
t.pencolor("#fff2a8")
t.fillcolor("#fff2a8")
t.begin_fill()
t.circle(radius)
t.end_fill()

# Cut out the crescent by covering part of the disk with background colour.
t.penup()
t.goto(55, -radius)
t.setheading(0)
t.pendown()
t.pencolor("#081229")
t.fillcolor("#081229")
t.begin_fill()
t.circle(radius)
t.end_fill()

# Drawing window stays open until you close it.
Screen().mainloop()
