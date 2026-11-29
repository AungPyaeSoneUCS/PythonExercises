from turtle import *

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Forward 2")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


forward(200)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
