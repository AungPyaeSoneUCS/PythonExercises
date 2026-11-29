from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Snowflake")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


arm = int(80)
t = Turtle()
t.color("lightblue")
for _ in range(6):
    for _ in range(3):
        t.forward(arm)
        t.backward(arm)
        t.left(60)
    t.forward(arm)
    t.backward(arm)
    t.left(60)
# Drawing window stays open until you close it.
Screen().mainloop()
