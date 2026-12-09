from turtle import Turtle

class Spaceship(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.shape("spaceship")
        self.setheading(90)
        self.goto(0,-270)

    def left(self):
        if self.xcor() > -360:
            self.setx(self.xcor() - 30)

    def right(self):
        if self.xcor() < 350:
            self.setx(self.xcor() + 30)