# reference: http://tw511.com/a/01/9703.html
# https://www.yisu.com/zixun/244857.html
# https://developer.51cto.com/art/202008/624966.htm
# https://www.jianshu.com/p/f244b0681021
import random
import turtle


t = turtle.Turtle()
w = turtle.Screen()

def tree(branchLen, t):
  if branchLen > 3:
        if 8 <= branchLen <= 12:
            if random.randint(0, 2) == 0:
                t.pencolor('snow')
            else:
                t.pencolor('lightcoral')
            t.pensize(branchLen / 3)
        elif branchLen < 8:
            if random.randint(0, 1) == 0:	
                t.pencolor('snow')
            else:
        	      t.pencolor('lightcoral')
            t.pensize(branchLen / 2)
        else :
   	        t.pencolor('sienna')
   	        t.pensize(branchLen / 10)
        t.forward(branchLen)
        a = 1.5 * random.random()
        t.right(20*a)
        b = 1.5 * random.random()
        tree(branchLen-10*b, t)
        t.left(40*a)
        tree(branchLen-10*b, t)
        t.right(20*a)
        t.up()
        t.backward(branchLen)
        t.down()

def petal(m, t): # 树下花瓣
    for i in range(m):
        a = 200 - 400 * random.random()
        b = 10 - 20 * random.random()
        t.up()
        t.forward(b)
        t.left(90)
        t.forward(a)
        t.down()
        t.pencolor("lightcoral")
        t.circle(1)
        t.up()
        t.backward(a)
        t.right(90)
        t.backward(b)

def  main():
  w.bgcolor('black')
  t.left(90)
  for i in range(int(input('How many trees? '))):
    t.up()
    t.goto(random.randint(-150,150), -180)
    t.down()
    tree(65, t) 
    petal(10,t)


main()
