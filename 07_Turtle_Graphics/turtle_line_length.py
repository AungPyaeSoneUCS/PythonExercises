from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Line Length")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(160)
t = Turtle()
t.forward(length)
# Drawing window stays open until you close it.
Screen().mainloop()
