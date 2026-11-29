from turtle import Turtle, Screen
import math

screen = Screen()
screen.title("Flag of Myanmar")
screen.setup(width=820, height=560)
screen.bgcolor("#eef3ff")
t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(2)

def rect(x, y, w, h, colour):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.pencolor(colour)
    t.fillcolor(colour)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.right(90)
        t.forward(h)
        t.right(90)
    t.end_fill()
    t.penup()

def disc(x, y, r, colour):
    t.penup()
    t.goto(x, y - r)
    t.setheading(0)
    t.pendown()
    t.pencolor(colour)
    t.fillcolor(colour)
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()

def star(x, y, r, colour, points=5):
    if points != 5:
        raise ValueError("This star function draws a five-pointed star")

    t.penup()
    t.goto(x, y + r)
    t.pendown()
    t.pencolor(colour)
    t.fillcolor(colour)
    t.begin_fill()

    # Start at the top point and alternate outer and inner vertices.
    for i in range(10):
        angle = math.radians(90 - i * 36)
        radius = r if i % 2 == 0 else r * 0.382
        t.goto(x + radius * math.cos(angle), y + radius * math.sin(angle))
    t.goto(x, y + r)

    t.end_fill()
    t.penup()

def line(x1, y1, x2, y2, colour, width=3):
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.pencolor(colour)
    t.pensize(width)
    t.goto(x2, y2)
    t.penup()

def poly(points, colour):
    t.penup()
    t.goto(points[0][0], points[0][1])
    t.pendown()
    t.pencolor(colour)
    t.fillcolor(colour)
    t.begin_fill()
    for x, y in points[1:]:
        t.goto(x, y)
    t.goto(points[0][0], points[0][1])
    t.end_fill()
    t.penup()

def crescent(x, y, r, outer, cover):
    disc(x, y, r, outer)
    disc(x + r * 0.45, y + r * 0.1, r * 0.85, cover)

def pole():
    rect(-236, 190, 10, 410, "#8d99ae")
    disc(-231, 205, 8, "#ffd166")

# Soft white panel behind the flag
rect(-215, 135, 370, 250, "#ffffff")

rect(-210, 130.0, 360, 80.0, "#fecb00")
rect(-210, 50.0, 360, 80.0, "#34b233")
rect(-210, -30.0, 360, 80.0, "#ea2839")
star(-30, 10, 65, "#ffffff", 5)

pole()
t.penup()
t.goto(0, -195)
t.hideturtle()
# Drawing window stays open until you close it.
screen.mainloop()
