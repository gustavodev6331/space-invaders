from turtle import Turtle

class Spaceship(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.goto(0,-270)

    def left(self):
        if self.xcor() > -360:
            self.setx(self.xcor() - 30)

    def right(self):
        if self.xcor() < 350:
            self.setx(self.xcor() + 30)