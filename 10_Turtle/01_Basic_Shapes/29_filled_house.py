import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Filled House")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
t.speed(5)

#Draw Square
t.penup()
t.goto(-100,-100)
t.pendown()
t.fillcolor("lightblue")
t.begin_fill()

for i in range(4):
    t.forward(200)
    t.right(90)

t.end_fill()
#Draw triangle
t.penup()
t.goto(-100,100)
t.pendown()
t.fillcolor("brown")
t.begin_fill()

t.forward(200)
t.left(120)
t.forward(200)
t.left(120)
t.forward(200)

t.end_fill()

# Drawing window stays open until you close it.
turtle.mainloop()
