from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Animal Bird")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolor(colour)
t.pensize(max(1, size // 150))
t.hideturtle()

# Body
t.penup()
t.goto(0, -size / 3)
t.setheading(0)
t.pendown()
t.begin_fill()
t.circle(size / 3)
t.end_fill()

# Wings
wing_radius = size / 5
for x in (-size / 4, size / 4):
    t.penup()
    t.goto(x, size / 12)
    t.pendown()
    t.setheading(90)
    t.circle(wing_radius, 100)

# Head
head_radius = size / 4
t.penup()
t.goto(-head_radius, size / 2)
t.setheading(0)
t.pendown()
t.begin_fill()
t.circle(head_radius)
t.end_fill()

# Eyes
for x in (-size / 10, size / 10):
    t.penup()
    t.goto(x, size * 0.62)
    t.pendown()
    t.dot(max(4, size // 30), "white")
    t.dot(max(2, size // 60), "black")

# Beak
t.penup()
t.goto(head_radius * 0.75, size * 0.55)
t.setheading(0)
t.pendown()
t.begin_fill()
t.setheading(-35)
t.forward(size / 8)
t.setheading(145)
t.forward(size / 8)
t.setheading(90)
t.forward(size / 8)
t.end_fill()

# Feet
t.color(colour)
t.pensize(max(2, size // 100))
for x in (-size / 8, size / 8):
    t.penup()
    t.goto(x, -size / 3)
    t.setheading(-90)
    t.pendown()
    t.forward(size / 6)
    t.setheading(210)
    t.forward(size / 10)
    t.backward(size / 10)
    t.setheading(-30)
    t.forward(size / 10)

# Drawing window stays open until you close it.
Screen().mainloop()
