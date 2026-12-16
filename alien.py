from turtle import Turtle

class Alien(Turtle):
    def __init__(self, x, y):
        super().__init__()
        self.shape("alien")
        self.color("white")
        self.penup()
        self.goto(x, y)
        self.setheading(90)



    def move(self):
        self.setx(self.xcor() + 10)