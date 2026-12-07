import turtle
from spaceship import Spaceship


turtle.title("Space Invaders")
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)

spaceship = Spaceship()


screen.listen()
screen.onkey(spaceship.left, "Left")
screen.onkey(spaceship.right, "Right")


screen.exitonclick()