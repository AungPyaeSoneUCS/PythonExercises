

# Polished standalone artwork - no keyboard input required.
_screen = __import__("turtle").Screen()
_screen.title("Turtle Name Letters 2")
_screen.setup(width=760, height=680)
_screen.bgcolor("#f4f0ff")
__import__("turtle").colormode(255)
from turtle import*
pensize(5)
color("blue")
penup()
goto(-250,100)
pendown()

forward(200)
delay(60)
back(100)
delay(60)
right(90)
delay(60)
forward(200)
delay(60)

#move to the next letter

penup()
back(200)
left(90)
forward(150)
pendown()
color("green")

#The Letter I

right(90)
delay(180)
forward(200)
delay(180)

#move to the next letter

penup()
back(200)
left(90)
forward(150)
pendown()
color("red")

#The Letter N
color("red")
right(90)
delay(180)
forward(200)
delay(180)
back(200)
delay(180)
left(30)
delay(180)
forward(220)
delay(180)
left(150)
delay(180)
forward(220)
delay(180)


try:
# Drawing window stays open until you close it.
    _screen.mainloop()
except Exception:
    pass
