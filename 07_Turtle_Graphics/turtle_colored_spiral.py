

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Colored Spiral")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
from turtle import*

for step in range(100):
  for c in('blue','green','red'):
    color(c)
    forward(step)
    right(40)

try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
