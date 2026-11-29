import turtle


# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Colorful Pattern")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
t=turtle.Turtle()
s=turtle.Screen()
s.bgcolor('black')
t.width(3)
t.speed(25)
col=('magneta','yellow','green')

for i in range(500):
  t.pencolor(col[i%3])
  t.forward(i*4)
  t.right(121)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
