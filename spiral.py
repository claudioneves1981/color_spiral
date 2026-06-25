import turtle
import colorsys

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
turtle.tracer(3, 0)
h = 0.1
n = 150

for i in range(540):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    h += 1/n
    t.color(c)
    t.up()
    t.forward(i * 0.3)
    t.down()
    t.circle(i * 0.3, 60)
    t.left(121)
    t.width(i / 100 + 1)
    
turtle.done()