from turtle import Screen,Turtle
from PongPaddle import Paddle
from Ball import Ball
from Scoreboard import Scoreboard
import time
screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800,height=600)
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
point = Scoreboard()

screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")
screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.xcor() < 320 and ball.distance(r_paddle) <= 80 or ball.xcor() < -320 and ball.distance(l_paddle) <= 85:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset_position()
        point.l_point()

    if ball.xcor() < -380:
        ball.reset_position()
        point.r_point()


screen.exitonclick()