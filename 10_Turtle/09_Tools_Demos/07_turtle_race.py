from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Turtle Race")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


import random
steps = int(20)
a = Turtle(); b = Turtle(); a.color("red"); b.color("blue")
for _ in range(steps):
    a.forward(random.randint(1, 10)); b.forward(random.randint(1, 10))
# Drawing window stays open until you close it.
Screen().mainloop()
