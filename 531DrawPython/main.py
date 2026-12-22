# 繪製小蟒蛇 https://codertw.com/%E7%A8%8B%E5%BC%8F%E8%AA%9E%E8%A8%80/365262/

import turtle    
def drawPython(rad, angle, len, neckrad):
  for _ in range(len):
    turtle.circle(rad, angle)
    turtle.circle(-rad, angle)
    turtle.circle(rad, angle/2)
    turtle.forward(rad/2) 
    turtle.circle(neckrad, 180)
    turtle.forward(rad/4)

turtle.Screen().setup(800, 400, 0, 0)
turtle.pensize(20) # 畫筆尺寸
turtle.pencolor("green")
turtle.setheading(-40)  # 前進的方向
drawPython(50, 80, 2, 15)