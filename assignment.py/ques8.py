import turtle
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(1500)
colors = ["red","yellow","blue","green","purple","orange"]
for i in range(1300):
    t.pencolor(colors[i % 6])
    t.forward(i * 2)
    t.right(61)
turtle.done()    