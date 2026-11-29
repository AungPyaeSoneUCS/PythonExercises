from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Pine Tree")
_screen.setup(width=760, height=680)
_screen.bgcolor("#e9f5ff")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)

# Ground
t.penup()
t.goto(-380, -230)
t.setheading(0)
t.pendown()
t.pencolor("#74a85a")
t.fillcolor("#74a85a")
t.begin_fill()
t.goto(380, -230)
t.goto(380, -340)
t.goto(-380, -340)
t.goto(-380, -230)
t.end_fill()

# Trunk
t.penup()
t.goto(-34, -230)
t.setheading(0)
t.pendown()
t.pencolor("#6f4a32")
t.fillcolor("#7c5638")
t.begin_fill()
for x, y in ((34, -230), (34, 40), (-34, 40), (-34, -230)):
    t.goto(x, y)
t.goto(-34, -230)
t.end_fill()

# Layered evergreen branches
levels = [
    (0, 220, 95),
    (0, 145, 125),
    (0, 55, 155),
    (0, -40, 185),
]

for cx, top_y, width in levels:
    base_y = top_y - 150
    t.penup()
    t.goto(cx, top_y)
    t.setheading(0)
    t.pendown()
    t.pencolor("#1f5d42")
    t.fillcolor("#2d7a50")
    t.begin_fill()
    t.goto(cx - width, base_y)
    t.goto(cx - width * 0.45, base_y + 25)
    t.goto(cx - width * 0.65, base_y + 20)
    t.goto(cx, top_y)
    t.goto(cx + width * 0.65, base_y + 20)
    t.goto(cx + width * 0.45, base_y + 25)
    t.goto(cx + width, base_y)
    t.goto(cx, top_y)
    t.end_fill()

# Snow on upper branches
t.pencolor("#f7fbfd")
t.pensize(8)
for y in (155, 65, -25):
    t.penup()
    t.goto(-70, y)
    t.setheading(0)
    t.pendown()
    t.forward(140)

# Drawing window stays open until you close it.
Screen().mainloop()
