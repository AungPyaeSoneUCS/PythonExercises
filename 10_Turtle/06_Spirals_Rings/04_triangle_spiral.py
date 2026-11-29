from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Spiral Triangle Drawing")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


step = int(25)
turns = int(6)
t = Turtle()
t.speed(0)
for i in range(turns * 3):
    t.forward(i * step / 20)
    t.left(360 / 3 + 2)
# Drawing window stays open until you close it.
Screen().mainloop()
