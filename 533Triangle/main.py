# turtleSTriangle.py
# http://lms.ctl.cyut.edu.tw/sys/read_attach.php?id=2183580
# (Sierpinsky triangle algorithm)
import turtle
def striangle(myTurtle, depth, base):
  myTurtle.down()
  if depth == 0:
    myTurtle.begin_fill()
    for i in 0,1,2:
      myTurtle.forward(base)
      myTurtle.left(120)
    myTurtle.end_fill()
  else:
    for i in 0,1,2:
      striangle(myTurtle, depth-1, base)
      myTurtle.up()
      myTurtle.forward(base*2**depth)
      myTurtle.left(120)
      myTurtle.down()
screen = turtle.Screen()
triangle = turtle.Turtle()
triangle.speed(0)
triangle.reset()
striangle(triangle, 4, 10)
screen.exitonclick()

