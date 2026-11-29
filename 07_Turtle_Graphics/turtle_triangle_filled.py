

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Triangle Filled")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
from turtle import*
pensize(5)
fillcolor("yellow")
begin_fill()
pendown()

forward(300)
delay(180)
left(120)
forward(300)
left(120)
forward(300)
left(120)
end_fill()

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
