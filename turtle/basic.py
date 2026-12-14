import turtle

#importing the turtle library

#lets make our pen in turtle library
pen = turtle.Turtle()
#setting up the color of pen
pen.color("white")
#setting the size of the pen
pen.pensize(3)
#settiong the speed of the pen
pen.speed(3)

#lets make our screen using turtle library
screen = turtle.Screen()
#our window's bg color setting
screen.bgcolor("black")
#naming our window 
screen.title("Basics of Turtle library")
#setup of window(dimension)
screen.setup(600,400)

#Our main program will be hre
pen.dot(30,"red")#makes an dot of  siize 30 and red colour

#hiding our pen
turtle.hideturtle()
#closing our library 
turtle.done()
#making our window open
screen.mainloop()