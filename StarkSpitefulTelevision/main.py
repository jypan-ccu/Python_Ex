
import turtle
import random
screen = turtle.Screen()
screen.colormode(255)
screen.bgcolor("black")


t=turtle.Turtle()
t.speed(10)
for x in range(30):
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    t.color(r,g,b)

    x = random.randint(-250, 250)  
    y= random.randint(-250, 250)  
    t.penup()
    t.goto(x,y)
    t.pendown()
    for i in range(36):
        t.forward(100)
        t.backward(100)
        t.left(10)
exit(0)

for c in ['red', 'green', 'yellow', 'blue']:
    '''    
    t.color(c)
    '''
    t.forward(45)
    t.left(90)
    

