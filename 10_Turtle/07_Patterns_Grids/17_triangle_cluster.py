from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Cluster Triangle")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


count = int(12)
size = int(120)
t = Turtle()
t.speed(0)
for i in range(count):
    for _ in range(3): t.forward(size / 4); t.left(120)
    t.left(60)
# Drawing window stays open until you close it.
Screen().mainloop()
