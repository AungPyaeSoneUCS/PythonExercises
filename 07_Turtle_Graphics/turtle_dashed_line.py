from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Dashed Line")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


dash = int(25)
count = int(12)
t = Turtle()
for _ in range(count):
    t.pendown()
    t.forward(dash)
    t.penup()
    t.forward(dash)
# Drawing window stays open until you close it.
Screen().mainloop()
