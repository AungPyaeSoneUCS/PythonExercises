from turtle import Turtle, Screen
import math

screen = Screen()
screen.title("Letter S - Hard")
screen.setup(width=760, height=680)
screen.bgcolor("#f8f4ff")
t = Turtle()
t.speed(0)
t.hideturtle()
t.pensize(8)

MAIN = "#9b5de5"
ACCENT = "#f15bb5"
GLOW = "#00f5d4"

def stroke(points, colour=None, width=8):
    colour = colour or MAIN
    t.penup()
    t.goto(points[0][0], points[0][1])
    t.pendown()
    t.pencolor(colour)
    t.pensize(width)
    for x, y in points[1:]:
        t.goto(x, y)
    t.penup()

def arc(cx, cy, r, start, end, colour=None, width=8, steps=48):
    colour = colour or MAIN
    points = []
    for i in range(steps + 1):
        angle = math.radians(start + (end - start) * i / steps)
        points.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    stroke(points, colour, width)

def fill_poly(points, colour):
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

def dot(x, y, r, colour):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(r, colour)
    t.penup()

def sparkle(x, y, colour):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.pencolor(colour)
    t.pensize(2)
    for _ in range(4):
        t.forward(11)
        t.backward(11)
        t.left(90)
    t.penup()

def frame():
    stroke([(-190, 165), (190, 165), (190, -165), (-190, -165), (-190, 165)], GLOW, 3)
    dot(-175, 150, 8, ACCENT)
    dot(175, 150, 8, ACCENT)
    dot(-175, -150, 8, ACCENT)
    dot(175, -150, 8, ACCENT)

frame()
stroke([(58, 78), (0, 102), (-58, 72), (-58, 30), (0, 5), (58, -28), (58, -70), (0, -100), (-58, -75)])
sparkle(125, 60, ACCENT)

sparkle(-135, -120, ACCENT)
sparkle(0, 120, GLOW)
sparkle(135, -120, ACCENT)
sparkle(-135, 120, GLOW)
sparkle(0, -120, ACCENT)
sparkle(135, 120, GLOW)
t.penup()
t.goto(0, -200)
t.hideturtle()
# Drawing window stays open until you close it.
screen.mainloop()
