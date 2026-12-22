# drawtree.py
# Python+Turtle動態繪製一棵樹例項分享
# https://www.itread01.com/article/1516084138.html
import turtle
  
def tree(plist, l, a, f):
  """ plist is list of pens
  l is length of branch
  a is half of the angle between 2 branches
  f is factor by which branch is shortened
  from level to level."""
  if l > 5: 
    lst = []
    for p in plist:
      p.forward(l)#Move the turtle forward by the specified distance, in the direction the turtle is headed.
      q = p.clone()#Create and return a clone of the turtle with same position, heading and turtle properties.
      p.left(a) #Turn turtle left by angle units
      q.right(a)# turn turtle right by angle units, nits are by default degrees, but can be set via the degrees() and radians() functions.
      lst.append(p)
      lst.append(q)
    tree(lst, l*f, a, f)
  
def main():
  p = turtle.Turtle()
  p.color("green")
  p.pensize(5)
  p.hideturtle() #Make the turtle invisible because hiding the turtle speeds up the drawing observably.
  p.speed(10)
  p.left(90)# Turn turtle left by angle units. direction
  
  p.penup() #Pull the pen up – no drawing when moving.
  p.goto(0,-200)#Move turtle to an absolute position. If the pen is down, draw line. Do not change the turtle's orientation.
  p.pendown()# Pull the pen down – drawing when moving. 
    
  t = tree([p], 200, 65, 0.6375)
    
main()
