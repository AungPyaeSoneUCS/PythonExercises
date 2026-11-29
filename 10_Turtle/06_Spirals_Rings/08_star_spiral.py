from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Spiral Star Drawing")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


step = int(25)
count = int(18)
t = Turtle()
t.speed(0)
for i in range(count):
    t.forward(i * step / 10)
    t.left(144)
# Drawing window stays open until you close it.
Screen().mainloop()
