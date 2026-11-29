from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Symbol Crescent")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.circle(size, 180)
t.left(180)
t.circle(size * 0.8, 180)
# Drawing window stays open until you close it.
Screen().mainloop()
