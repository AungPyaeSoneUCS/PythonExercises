from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Ruler")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(250)
t = Turtle()
t.speed(0)
t.forward(length)
for i in range(length // 10 + 1):
    t.left(90); t.forward(10 if i % 5 == 0 else 5); t.backward(10 if i % 5 == 0 else 5); t.right(90); t.forward(10)
# Drawing window stays open until you close it.
Screen().mainloop()
