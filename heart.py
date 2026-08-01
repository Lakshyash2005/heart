import turtle
import math 
import random
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)
colors = ["red","blue","lime","yellow", "cyan","magenta", "orange", "pink"]
y_offset = -50

for i in range (120):
    t.penup()
    t.goto(0, 40 + y_offset)
    angle = i * (math.pi*2)/120
    x = 16 *(math.sin(angle)** 3)*15
    y = (13*math.cos(angle) - 5*math.cos(2*angle) - 2 *math.cos(3*angle)-math.cos(4 *angle))*15 + y_offset
    c = random.choice(colors)
    t.color(c)
    t.pendown()
    t.goto(x,y)
    for _ in range(8):
        t.forward(6)
        t.backward(6)
        t.right(45)
    screen.update()
    time.sleep(0.08)
turtle.done()
