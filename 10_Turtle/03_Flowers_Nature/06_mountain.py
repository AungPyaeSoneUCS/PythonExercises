from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Mountain")
_screen.setup(width=760, height=680)
_screen.bgcolor("#dff3ff")

t = Turtle()
t.speed(0)
t.hideturtle()


def polygon(points, fill, outline=None):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.fillcolor(fill)
    t.pencolor(outline or fill)
    t.begin_fill()
    for point in points[1:]:
        t.goto(point)
    t.goto(points[0])
    t.end_fill()


# Sky and distant clouds
t.penup()
t.goto(245, 210)
t.pendown()
t.pencolor("#f9fbca")
t.fillcolor("#fff7a8")
t.begin_fill()
t.circle(48)
t.end_fill()

for cx, cy in ((-260, 190), (120, 230), (-40, 250)):
    t.penup()
    t.goto(cx - 55, cy)
    t.pendown()
    t.pencolor("#ffffff")
    t.fillcolor("#ffffff")
    t.begin_fill()
    t.circle(24)
    t.circle(24)
    t.end_fill()

# Snow-covered back mountain
polygon(
    [(-380, -80), (-185, 245), (-55, -80)],
    "#a9b7c6",
    "#8f9ba8",
)
polygon(
    [(-185, 245), (-235, 185), (-205, 190), (-185, 155),
     (-155, 190), (-125, 170), (-55, -80), (-185, 245)],
    "#f5f7fa",
)

# Large foreground mountain
polygon(
    [(-290, -250), (-20, 300), (290, -250)],
    "#66727d",
    "#4d5963",
)

# Mountain faces and ridges
polygon([(-20, 300), (-290, -250), (70, -250)], "#596773", "#596773")
polygon([(-20, 300), (70, -250), (290, -250)], "#7d8790", "#7d8790")

# Snow-covered peak
polygon(
    [(-20, 300), (-105, 145), (-62, 160), (-28, 118),
     (12, 165), (55, 145), (125, 65), (90, 82),
     (52, 75), (-20, 300)],
    "#eef5f6",
    "#dfe8ea",
)

# Pine forest at the base
t.pensize(2)
for cx, base_y in [
    (-310, -220), (-270, -225), (-225, -230), (-175, -235),
    (185, -235), (230, -225), (275, -220), (320, -215),
]:
    height = 55
    t.penup()
    t.goto(cx, base_y)
    t.pendown()
    t.pencolor("#1f4d36")
    t.fillcolor("#2f6b48")
    t.begin_fill()
    t.goto(cx - 32, base_y)
    t.goto(cx - 10, base_y + 30)
    t.goto(cx - 22, base_y + 30)
    t.goto(cx, base_y + height)
    t.goto(cx + 22, base_y + 30)
    t.goto(cx + 10, base_y + 30)
    t.goto(cx + 32, base_y)
    t.goto(cx, base_y)
    t.end_fill()

# Lake and reflected foreground
polygon([(-380, -250), (380, -250), (380, -330), (-380, -330)], "#75bde0")
t.pensize(3)
t.pencolor("#d7eff7")
for y in (-270, -292, -315):
    t.penup()
    t.goto(-250, y)
    t.pendown()
    t.goto(250, y)

# Drawing window stays open until you close it.
Screen().mainloop()
