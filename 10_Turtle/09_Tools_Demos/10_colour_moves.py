import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Colour Moves")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
amul =turtle.Turtle()
amul.shape()
turtle.delay(500)
amul.shape("turtle")
amul.color()
amul.forward(100)
amul.color("red")
amul.forward(100)
amul.color("blue","green")
amul.backward(300)
amul.color(120,40,50)



try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
