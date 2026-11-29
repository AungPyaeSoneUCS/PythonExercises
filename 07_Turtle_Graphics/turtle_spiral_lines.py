from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Spiral Lines")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


step = int(25)
t = Turtle()
for i in range(60):
    t.forward(i * step / 10)
    t.right(89)
# Drawing window stays open until you close it.
Screen().mainloop()
