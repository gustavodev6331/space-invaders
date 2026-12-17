import turtle
from spaceship import Spaceship
from alien import Alien

turtle.title("Space Invaders")
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)

spaceship_shape = (
    (0, 20),
    (-5, 10),
    (-5, 0),
    (-15, -10),
    (-10, -15),
    (-5, -12),
    (0, -15),
    (5, -12),
    (10, -15),
    (15, -10),
    (5, 0),
    (5, 10)
)

screen.register_shape("spaceship", spaceship_shape)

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

aliens = []

alien_speed = 10
alien_direction = 1


for i in range(3):
    for j in range(5):
        alien = Alien(-200 + j * 100, 200 - i * 60)
        aliens.append(alien)

def move_aliens():
    global alien_direction
    global alien_speed
    reached_edge = False

    for alien in aliens:
        alien.setx(alien.xcor() + alien_speed * alien_direction)

        if alien.xcor() > 370 or alien.xcor() < -370:
            reached_edge = True

    if reached_edge:
        alien_direction *= -1
        alien_speed += 5

        for alien in aliens:
            alien.sety(alien.ycor() - 15)

    screen.ontimer(move_aliens, 100)



move_aliens()

screen.exitonclick()