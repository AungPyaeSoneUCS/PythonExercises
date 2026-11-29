from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Letter F")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(120)
colour = "#f15bb5"
t = Turtle()
t.speed(3)
t.color(colour)
t.forward(size / 2); t.backward(size / 2); t.right(90); t.forward(size / 2); t.backward(size / 2); t.right(90); t.forward(size / 2)
# Drawing window stays open until you close it.
Screen().mainloop()
