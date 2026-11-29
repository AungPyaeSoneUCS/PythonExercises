

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Empty Exercise 5")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


# Fallback artwork
_screen.title("Decorative Star Artwork")
t = __import__("turtle").Turtle()
t.speed(0)
t.hideturtle()
for colour in ("#f15bb5", "#ffb703", "#4cc9f0", "#7b2cbf"):
    t.color(colour)
    for _ in range(5):
        t.forward(120)
        t.right(144)
    t.left(20)


try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
