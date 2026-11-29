from turtle import Turtle, Screen
import math

# Polished standalone artwork - no keyboard input required.
_screen = Screen()
_screen.title("Nature Sun")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")

radius = 95
ray_start = 105
ray_length = 55

t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(3)

# Draw alternating triangular rays around the sun.
t.color("#f97316", "#ffb703")
for i in range(16):
    angle = math.radians(i * 22.5)
    sin_angle = math.sin(angle)
    cos_angle = math.cos(angle)

    base_left = (
        ray_start * cos_angle - 10 * sin_angle,
        ray_start * sin_angle + 10 * cos_angle,
    )
    base_right = (
        ray_start * cos_angle + 10 * sin_angle,
        ray_start * sin_angle - 10 * cos_angle,
    )
    tip = (
        (ray_start + ray_length) * cos_angle,
        (ray_start + ray_length) * sin_angle,
    )

    t.penup()
    t.goto(base_left)
    t.pendown()
    t.begin_fill()
    t.goto(tip)
    t.goto(base_right)
    t.goto(base_left)
    t.end_fill()

# Draw the circular sun face centered at the origin.
t.penup()
t.goto(0, -radius)
t.setheading(0)
t.pendown()
t.pencolor("#fb8500")
t.fillcolor("#ffcc33")
t.begin_fill()
t.circle(radius)
t.end_fill()

# Drawing window stays open until you close it.
Screen().mainloop()
