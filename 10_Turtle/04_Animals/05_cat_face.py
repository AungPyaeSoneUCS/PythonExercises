import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Cat Drawing")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(0)
t.width(3)

# ---------- Head ----------
t.penup()
t.goto(0, -20)
t.pendown()
t.color("black", "orange")
t.begin_fill()
t.circle(80)
t.end_fill()

# ---------- Left Ear ----------
t.penup()
t.goto(-60, 80)
t.pendown()
t.begin_fill()
t.goto(-90, 140)
t.goto(-20, 120)
t.goto(-60, 80)
t.end_fill()

# ---------- Right Ear ----------
t.penup()
t.goto(60, 80)
t.pendown()
t.begin_fill()
t.goto(90, 140)
t.goto(20, 120)
t.goto(60, 80)
t.end_fill()

# ---------- Eyes ----------
for x in [-30, 30]:
    t.penup()
    t.goto(x, 30)
    t.pendown()
    t.color("black", "white")
    t.begin_fill()
    t.circle(10)
    t.end_fill()

# ---------- Pupils ----------
for x in [-30, 30]:
    t.penup()
    t.goto(x, 32)
    t.pendown()
    t.color("black")
    t.begin_fill()
    t.circle(4)
    t.end_fill()

# ---------- Nose ----------
t.penup()
t.goto(0, 10)
t.pendown()
t.color("pink")
t.begin_fill()
t.circle(5)
t.end_fill()

# ---------- Mouth ----------
t.penup()
t.goto(-10, 0)
t.pendown()
t.color("black")
t.setheading(-60)
t.circle(20, 60)

t.penup()
t.goto(10, 0)
t.pendown()
t.setheading(-120)
t.circle(-20, 60)

# ---------- Whiskers ----------
for y in [5, 0, -5]:
    t.penup()
    t.goto(-20, y)
    t.pendown()
    t.forward(-40)

    t.penup()
    t.goto(20, y)
    t.pendown()
    t.forward(40)

# Drawing window stays open until you close it.
turtle.done()
