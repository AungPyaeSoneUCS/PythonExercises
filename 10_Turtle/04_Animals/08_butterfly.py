from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Animal Butterfly")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)



def curve(points, steps=20):
    p0, p1, p2, p3 = points
    for i in range(steps + 1):
        u = i / steps
        v = 1 - u
        x = v ** 3 * p0[0] + 3 * v ** 2 * u * p1[0] + 3 * v * u ** 2 * p2[0] + u ** 3 * p3[0]
        y = v ** 3 * p0[1] + 3 * v ** 2 * u * p1[1] + 3 * v * u ** 2 * p2[1] + u ** 3 * p3[1]
        t.goto(x, y)


def draw_wing(side, fill_color):
    # side is -1 for left and 1 for right
    t.fillcolor(fill_color)
    t.pencolor("#3b1f3f")
    t.pensize(3)

    t.begin_fill()
    t.penup()
    t.goto(0, 45)
    t.pendown()
    t.goto(side * 8, 110)
    curve(((side * 8, 110), (side * 95, 240), (side * 195, 185), (side * 175, 55)))
    curve(((side * 175, 55), (side * 150, -35), (side * 45, -70), (0, 35)))
    t.goto(0, 45)
    t.end_fill()

    t.begin_fill()
    t.penup()
    t.goto(0, 35)
    t.pendown()
    t.goto(side * 12, 15)
    curve(((side * 12, 15), (side * 120, -20), (side * 145, -155), (side * 55, -175)))
    curve(((side * 55, -175), (side * 25, -185), (side * 5, -105), (0, 35)))
    t.goto(0, 35)
    t.end_fill()


screen = Screen()
screen.title("Beautiful Butterfly")
screen.setup(width=700, height=650)
screen.bgcolor("#fff7df")

t = Turtle()
t.speed(0)
t.hideturtle()

# Upper and lower wings
draw_wing(-1, "#f15bb5")
draw_wing(1, "#f15bb5")

# Orange inner wing accents
t.pensize(2)
t.pencolor("#8d2679")
t.fillcolor("#ffb703")
for side in (-1, 1):
    t.penup()
    t.begin_fill()
    t.goto(side * 20, 90)
    t.pendown()
    curve(((side * 20, 90), (side * 75, 155), (side * 135, 125), (side * 145, 70)))
    curve(((side * 145, 70), (side * 120, 20), (side * 55, 10), (side * 20, 90)))
    t.end_fill()

# Decorative wing spots
t.pencolor("#ffffff")
t.fillcolor("#fff1a8")
for side in (-1, 1):
    for x, y, radius in (
        (side * 125, 145, 15),
        (side * 155, 70, 12),
        (side * 95, -55, 14),
        (side * 70, -135, 10),
    ):
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.begin_fill()
        t.circle(radius)
        t.end_fill()

# Wing vein details
t.pencolor("#9d4edd")
t.pensize(2)
for side in (-1, 1):
    for end_x, end_y in ((115, 135), (150, 55), (105, -70), (65, -140)):
        t.penup()
        t.goto(side * 15, 35)
        t.pendown()
        t.goto(side * end_x, end_y)

# Body
t.penup()
t.goto(0, 65)
t.pendown()
t.pencolor("#2b193d")
t.fillcolor("#2b193d")
t.begin_fill()
t.circle(18)
t.end_fill()

t.penup()
t.goto(0, -155)
t.pendown()
t.begin_fill()
t.circle(32)
t.end_fill()

t.penup()
t.goto(0, 20)
t.pendown()
t.setheading(-90)
t.pensize(15)
t.pencolor("#2b193d")
t.circle(18, 180)
t.penup()
t.goto(0, 15)
t.pendown()
t.setheading(-90)
t.forward(145)

# Antennae
t.pensize(3)
t.pencolor("#2b193d")
for side in (-1, 1):
    t.penup()
    t.goto(side * 8, 72)
    t.setheading(90)
    t.pendown()
    t.circle(side * 55, 75)
    t.dot(8, "#ffbe0b")

t.penup()
t.goto(0, -280)
t.pendown()
t.hideturtle()
# Drawing window stays open until you close it.
screen.mainloop()
