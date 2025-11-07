import turtle
import random

bob = turtle.Turtle()
bob.speed(0)
bob.width(2)

def spiral(lines=1000, angle=91, step=2):
    for times in range(lines):
        r = random.random()
        g = random.random()
        b = random.random()
        bob.pencolor(r, g, b)
        bob.forward(times * step)
        bob.right(angle)
