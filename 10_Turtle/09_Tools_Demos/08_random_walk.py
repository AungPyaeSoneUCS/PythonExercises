from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Random Walk")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


import random
steps = int(40)
t = Turtle()
t.speed(0)
for _ in range(steps):
    t.color(random.choice(["red", "green", "blue"]))
    t.forward(20); t.setheading(random.choice([0, 90, 180, 270]))
# Drawing window stays open until you close it.
Screen().mainloop()
