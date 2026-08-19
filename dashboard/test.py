import math
from turtle import *
def heart1(H):
    return 15*math.sin(H)**3
def heart2(H):
    return 12*math.cos(H)-5*math.cos(2*H)-2*math.cos(3*H)-math.cos(4*H)
speed(0.0)
bgcolor("black")
for i in range(6000):
    goto(heart1(i)*20, heart2(i)*20)
    for j in range(5):
        color('pink')
        goto(0,0)
done()