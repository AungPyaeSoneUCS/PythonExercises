from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Tool Compass Rose")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


size = int(90)
t = Turtle()
t.speed(0)
for label in ("N", "E", "S", "W"):
    t.forward(size); t.write(label, font=("Arial", 14, "normal")); t.backward(size); t.right(90)
# Drawing window stays open until you close it.
Screen().mainloop()
