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

keys = {
    "Up": False,
    "Down": False,
    "w": False,
    "s": False
}

def up_pressed():
    keys["Up"] = True

def up_released():
    keys["Up"] = False

def down_pressed():
    keys["Down"] = True

def down_released():
    keys["Down"] = False

def w_pressed():
    keys["w"] = True

def w_released():
    keys["w"] = False

def s_pressed():
    keys["s"] = True

def s_released():
    keys["s"] = False

screen.listen()

screen.onkeypress(up_pressed, "Up")
screen.onkeyrelease(up_released, "Up")

screen.onkeypress(down_pressed, "Down")
screen.onkeyrelease(down_released, "Down")

screen.onkeypress(w_pressed, "w")
screen.onkeyrelease(w_released, "w")

screen.onkeypress(s_pressed, "s")
screen.onkeyrelease(s_released, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if keys["Up"]:
        r_paddle.go_up()
    if keys["Down"]:
        r_paddle.go_down()
    if keys["w"]:
        l_paddle.go_up()
    if keys["s"]:
        l_paddle.go_down()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320:
        ball.bounce_x()

    if ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset_position()
        point.l_point()

    if ball.xcor() < -380:
        ball.reset_position()
        point.r_point()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 and ball.xmove > 0:
        ball.bounce_x()

    if ball.distance(l_paddle) < 50 and ball.xcor() < -320 and ball.xmove < 0:
        ball.bounce_x()


screen.exitonclick()
