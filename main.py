from turtle import *
t1 = Turtle()
t1.color('red')
t1.pensize(5)
t1.shape('turtle')
t1.pendown()
t1.speed(100)
def draw(x, y):
    t1.goto(x, y)

def move(x, y):
    t1.penup()
    t1.goto(x, y)
    t1.pendown()
def stepUp():
    t1.goto(t1.xcor(), t1.ycor() +5)
def stepDown():
    t1.goto(t1.xcor(), t1.ycor() -5)
def stepRight():
    t1.goto(t1.xcor() +5, t1.ycor())
def stepLeft():
    t1.goto(t1.xcor() -5, t1.ycor())
def color_green():
    t1.color('darkgreen')
def color_red():
    t1.color('red')
def color_beige():
    t1.color('beige')
def start_fill():
    t1.begin_fill()
def end_fill1():
    t1.end_fill()  

t1.ondrag(draw)
scr = t1.getscreen()
scr.onscreenclick(move)
scr.onkey(stepUp, 'Up')
scr.onkey(stepDown, 'Down')
scr.onkey(stepLeft, 'Left')
scr.onkey(stepRight, 'Right')
scr.onkey(color_beige, 'b')
scr.onkey(color_red, 'r')
scr.onkey(color_green, 'g')
scr.onkey(start_fill, '1')
scr.onkey(end_fill1, '2')
scr.listen()


