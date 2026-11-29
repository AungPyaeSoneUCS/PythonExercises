from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Snowflake")
_screen.setup(width=760, height=680)
_screen.bgcolor("#eaf7ff")

t = Turtle()
t.speed(0)
t.hideturtle()
t.pencolor("#4cc9f0")
t.pensize(5)
t.penup()
t.goto(0, 0)
t.pendown()


def draw_arm(length):
    # Main arm
    t.forward(length)
    tip = t.position()

    # Side branches at two distances from the center
    for distance in (length * 0.55, length * 0.78):
        t.penup()
        t.goto(0, 0)
        t.setheading(t.heading())
        t.forward(distance)
        t.pendown()

        t.right(45)
        t.forward(length * 0.28)
        t.backward(length * 0.28)
        t.left(90)
        t.forward(length * 0.28)
        t.backward(length * 0.28)
        t.right(45)

    t.penup()
    t.goto(tip)
    t.pendown()


# Draw six identical arms using a 60-degree rotation.
for _ in range(6):
    t.penup()
    t.goto(0, 0)
    t.setheading(_ * 60)
    t.pendown()
    draw_arm(180)

# Drawing window stays open until you close it.
Screen().mainloop()
