from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Animal Spider")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.fillcolor(colour)
t.begin_fill()
t.circle(size / 3)
t.end_fill()
for x in (-size / 2, size / 2):
    for y in (-size / 6, 0, size / 6):
        t.penup(); t.goto(x, y); t.pendown(); t.forward(size / 5)
for x in (-size / 8, size / 8):
    t.penup()
    t.goto(x, size / 5)
    t.pendown()
    t.dot(6)
t.penup()
t.goto(0, size / 10)
t.pendown()
t.circle(size / 12, 180)
# Drawing window stays open until you close it.
Screen().mainloop()
