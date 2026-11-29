from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Pattern Colour Stripes")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


length = int(160)
count = int(18)
t = Turtle()
t.speed(0)
for i in range(count):
    t.color(["red","green","blue","orange","purple"][i % 5])
    t.forward(length + i * 2)
    t.left(72)
# Drawing window stays open until you close it.
Screen().mainloop()
