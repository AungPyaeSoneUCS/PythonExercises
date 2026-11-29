import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Simple Car")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)

t = turtle.Turtle()
t.speed(3)

# Body of the car
t.forward(150)
t.left(90)
t.forward(50)
t.left(90)
t.forward(150)
t.left(90)
t.forward(50)

# Wheels
t.penup()
t.goto(30, -10)
t.pendown()
t.circle(15)

t.penup()
t.goto(120, -10)
t.pendown()
t.circle(15)

# Drawing window stays open until you close it.
turtle.done()
