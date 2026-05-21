import turtle

t= turtle.Turtle()

for i in range(0, 12):
    t.forward(200)
    t.right(30)
    t.forward(60)
    t.circle(20)
    t.penup()
    t.goto(0,0)
    t.pendown()

turtle.done()