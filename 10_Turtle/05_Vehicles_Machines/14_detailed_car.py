import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Detailed Car")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(5)

# ==== Car Body ====
t.penup()
t.goto(-100, -50)
t.pendown()
t.fillcolor("blue")
t.begin_fill()

t.forward(200)
t.left(90)
t.forward(50)
t.left(90)
t.forward(200)
t.left(90)
t.forward(50)

t.end_fill()

# ==== Car Roof ====
t.penup()
t.goto(-50, 0)
t.pendown()
t.setheading(45)
t.forward(70)
t.setheading(0)
t.forward(60)
t.setheading(-45)
t.forward(70)

# ==== Wheels ====
t.penup()
t.goto(-60, -60)
t.pendown()
t.fillcolor("black")
t.begin_fill()
t.circle(20)
t.end_fill()

t.penup()
t.goto(60, -60)
t.pendown()
t.begin_fill()
t.circle(20)
t.end_fill()

# ==== Finish ====
t.hideturtle()
# Drawing window stays open until you close it.
turtle.done()
