from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Art Mandala 3")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(160)
t = Turtle()
t.speed(0)
colours = ['purple', 'orange']
for i in range(20):
    t.color(colours[i % len(colours)])
    t.circle(size / 2, 60)
    t.left(60)
# Drawing window stays open until you close it.
Screen().mainloop()
