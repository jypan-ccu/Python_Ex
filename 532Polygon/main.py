# turtlePolygon.py
# http://lms.ctl.cyut.edu.tw/sys/read_attach.php?id=2183580

import turtle
import random
# Function to draw the polygon
def polygon(t, sides, length):
  for x in range(sides):
    t.forward(length)
    t.right(360/sides)

print('This program draws colorful polygons.')
numSides, sideLength , numPolygons= eval(input('Polygons: number of sides, side length, total number (e.g.: 4, 40, 1000): '))
screen = turtle.Screen()
myTurtle = turtle.Turtle()

screen.title("One thousand polygons")
screen.setup(500, 500)

myTurtle.hideturtle()
screen.tracer(False) # Do not update the graphics
for x in range(numPolygons):
# Choose a random spot
  xpos = random.randint(-200,200)
  ypos = random.randint(-200,200)
# Goto this spot
  myTurtle.penup()
  myTurtle.goto(xpos, ypos)
  myTurtle.pendown()
# Generate a random color
  red = random.random() # returns a number between 0 and 1
  green = random.random()
  blue = random.random()
# fill in our shape
  myTurtle.fillcolor(red, green, blue)
# Draw the polygon
  myTurtle.begin_fill()
  polygon(myTurtle, numSides, sideLength)
  myTurtle.end_fill()
# Update the screen with our drawing
screen.tracer(True)
screen.exitonclick()

