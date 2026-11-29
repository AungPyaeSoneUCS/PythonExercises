import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Robot Drawing")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(0)
t.width(3)

# ---------- Body ----------
t.penup()
t.goto(-60, -40)
t.pendown()
t.color("black", "lightgreen")
t.begin_fill()
for i in range(2):
    t.forward(120)
    t.left(90)
    t.forward(80)
    t.left(90)
t.end_fill()

# ---------- Head ----------
t.penup()
t.goto(-40, 40)
t.pendown()
t.color("black", "green")
t.begin_fill()
for i in range(4):
    t.forward(80)
    t.left(90)
t.end_fill()

# ---------- Eyes ----------
for x in [-20, 20]:
    t.penup()
    t.goto(x, 80)
    t.pendown()
    t.color("black", "white")
    t.begin_fill()
    t.circle(8)
    t.end_fill()

# ---------- Legs ----------
leg_positions = [(-50, -40), (30, -40)]
for x, y in leg_positions:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("black", "gray")
    t.begin_fill()
    for i in range(4):
        t.forward(20)
        t.left(90)
    t.end_fill()

# ---------- Arms ----------
arm_positions = [(-80, -10), (60, -10)]
for x, y in arm_positions:
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    for i in range(4):
        t.forward(20)
        t.left(90)
    t.end_fill()

# ---------- Antenna ----------
t.penup()
t.goto(0, 120)
t.pendown()
t.color("black")
t.forward(30)
t.circle(5)

# Drawing window stays open until you close it.
turtle.done()
