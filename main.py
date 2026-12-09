import turtle
from spaceship import Spaceship
from alien import Alien

turtle.title("Space Invaders")
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)

spaceship = Spaceship()


screen.listen()
screen.onkey(spaceship.left, "Left")
screen.onkey(spaceship.right, "Right")


alien_shape = (
    (-15, 10), (-10, 10), (-10, 15), (-5, 15),
    (-5, 10), (5, 10), (5, 15), (10, 15),
    (10, 10), (15, 10), (15, 5), (10, 5),
    (10, -5), (15, -5), (15, -10), (10, -10),
    (5, -10), (5, -5), (-5, -5), (-5, -10),
    (-10, -10), (-15, -10), (-15, -5),
    (-10, -5), (-10, 5), (-15, 5)
)


screen.register_shape("alien", alien_shape)

alien_shape = Alien()

screen.exitonclick()