from turtle import Turtle, Screen
import math

screen = Screen()
screen.title("Flag of Qatar")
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
    t.penup()
    t.goto(x + r, y)
    t.setheading(0)
    t.pendown()
    t.pencolor(colour)
    t.fillcolor(colour)
    t.begin_fill()
    for i in range(points * 2 + 1):
        angle = math.pi * i / points
        radius = r if i % 2 == 0 else r * 0.4
        t.goto(x + radius * math.cos(angle), y + radius * math.sin(angle))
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

rect(-210.0, 130, 180.0, 240, "#8a1538")
rect(-30.0, 130, 180.0, 240, "#ffffff")
poly([(-30, 130), (-18, 118), (-30, 106), (-42, 118)], "#ffffff")
poly([(-30, 106), (-18, 94), (-30, 82), (-42, 94)], "#ffffff")
poly([(-30, 82), (-18, 70), (-30, 58), (-42, 70)], "#ffffff")
poly([(-30, 58), (-18, 46), (-30, 34), (-42, 46)], "#ffffff")
poly([(-30, 34), (-18, 22), (-30, 10), (-42, 22)], "#ffffff")
poly([(-30, 10), (-18, -2), (-30, -14), (-42, -2)], "#ffffff")

pole()
t.penup()
t.goto(0, -195)
t.hideturtle()
# Drawing window stays open until you close it.
screen.mainloop()
