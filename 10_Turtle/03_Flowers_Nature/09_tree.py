from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Tree")
_screen.setup(width=760, height=680)
_screen.bgcolor("#e7f5ff")

t = Turtle()
t.speed(0)
t.hideturtle()


def polygon(points, fill, outline=None):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.pencolor(outline or fill)
    t.fillcolor(fill)
    t.begin_fill()
    for point in points[1:]:
        t.goto(point)
    t.goto(points[0])
    t.end_fill()


# Ground
polygon([(-380, -250), (380, -250), (380, -340), (-380, -340)], "#78a95b")

# Trunk
polygon(
    [(-48, -250), (-38, 25), (-25, 65), (25, 65), (38, 25), (48, -250)],
    "#80593b",
    "#68432d",
)

# Forked branches
t.pensize(18)
t.pencolor("#80593b")
t.penup()
t.goto(-18, 35)
t.setheading(145)
t.pendown()
t.forward(150)

t.penup()
t.goto(18, 35)
t.setheading(35)
t.pendown()
t.forward(150)

t.pensize(12)
t.penup()
t.goto(-125, 155)
t.setheading(115)
t.pendown()
t.forward(115)

t.penup()
t.goto(125, 155)
t.setheading(65)
t.pendown()
t.forward(115)

# Leaf clusters
clusters = [
    (-210, 175, 105), (-125, 220, 115), (-20, 235, 125),
    (90, 225, 115), (190, 175, 105), (-155, 125, 115),
    (155, 125, 115), (0, 145, 130),
]

for cx, cy, radius in clusters:
    t.penup()
    t.goto(cx, cy - radius)
    t.setheading(0)
    t.pendown()
    t.pencolor("#3d7b3f")
    t.fillcolor("#63a94f")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Lighter leaves for a natural texture
t.pencolor("#83c05a")
t.fillcolor("#83c05a")
for cx, cy, radius in [
    (-170, 205, 45), (-70, 260, 42), (55, 250, 48),
    (155, 205, 45), (-95, 155, 38), (75, 145, 42),
]:
    t.penup()
    t.goto(cx, cy - radius)
    t.pendown()
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Drawing window stays open until you close it.
Screen().mainloop()
