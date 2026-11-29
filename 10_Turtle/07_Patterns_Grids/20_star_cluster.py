from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Cluster Star")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


count = int(12)
size = int(120)
t = Turtle()
t.speed(0)
for i in range(count):
    for _ in range(5): t.forward(size / 3); t.right(144)
    t.left(72)
# Drawing window stays open until you close it.
Screen().mainloop()
