from turtle import Turtle

class Alien(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shape("alien")
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.goto(0, 200)