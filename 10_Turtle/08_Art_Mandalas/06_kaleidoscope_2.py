from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Art Kaleidoscope 2")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(160)
t = Turtle()
t.speed(0)
colours = ['cyan', 'magenta', 'yellow']
for i in range(14):
    t.color(colours[i % len(colours)])
    t.circle(size / 2, 60)
    t.left(52)
# Drawing window stays open until you close it.
Screen().mainloop()
