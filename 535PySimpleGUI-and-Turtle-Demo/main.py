import PySimpleGUI as sg
import turtle

screen = turtle.Screen()
screen.setup(500, 500)
myTurtle = turtle.Turtle()

sg.theme('DarkAmber')   # Add a touch of color
gui_rows = [[sg.Text('Turtle Remote Control')],
            [sg.T(' '  * 10), sg.Button('Forward')],
            [sg.Button('Left'), sg.T(' '  * 15), sg.Button('Right')],
            [sg.T(' '  * 10), sg.Quit(button_color=('black', 'orange'))]
            ]
window = sg.Window('Turtle Remote Control', gui_rows)

while (True):
    # This is the code that reads and updates your window
    event, values = window.read() #(timeout=50)
    print(event)
    if event in ('Quit', sg.WIN_CLOSED):
        break
    if event == 'Forward' :   myTurtle.forward(20)
    elif event == 'Left' :    myTurtle.left(10)
    elif event == 'Right' :   myTurtle.right(10)

window.close()  # Don't forget to close your window!
screen.exitonclick() #在使用者點擊螢幕時跳出程式