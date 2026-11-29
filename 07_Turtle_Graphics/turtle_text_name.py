from turtle import Turtle, Screen

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Text Name")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)


name = "Titan Edu"
t = Turtle()
t.write(name, font=("Arial", 24, "normal"))
# Drawing window stays open until you close it.
Screen().mainloop()
