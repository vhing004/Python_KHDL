import turtle;

t = turtle.Turtle()

for i in range(0, 6):
    t.forward(150)
    t.circle(10, 360)
    t.right(60)
    t.forward(45)
    t.circle(10, 360)
    t.penup()
    t.goto(0,0)
    t.pendown()
    
turtle.done()
