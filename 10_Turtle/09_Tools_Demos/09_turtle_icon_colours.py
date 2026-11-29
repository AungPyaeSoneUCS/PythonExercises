import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Icon Colour Demo")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
amul =turtle.Turtle()
turtle.delay(500)
amul.color("red")
amul.shape("turtle")
wn=turtle.Screen()
wn.bgcolor("black")
turtle.colormode()
turtle.colormode(255)
wn.bgcolor(170,30,20)


try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
