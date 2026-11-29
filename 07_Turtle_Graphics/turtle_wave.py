from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Wave")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


width = int(160)
height = int(60)
t = Turtle()
for x in range(width):
    t.goto(x - width // 2, height * (1 if x % 2 == 0 else -1))
# Drawing window stays open until you close it.
Screen().mainloop()
