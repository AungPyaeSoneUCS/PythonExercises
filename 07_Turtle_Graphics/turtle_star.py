from turtle import *

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Star")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


goto(-150,0)
bgcolor("black")
color("yellow")
speed(1)

begin_fill()
delay(60)
points=1

while points < 5:
    forward(250)
    delay(60)
    left(145)
    delay(60)
    points=points+1
    delay(60)
end_fill()

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
