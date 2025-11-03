from turtle import Turtle, Screen
import random
from ball import Ball
from paddle import Paddle
import time

from scoreboard import Scoreboard

game_is_on=True

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong game")
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))

ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(r_paddle.paddle_up, "Up")
screen.onkeypress(r_paddle.paddle_down, "Down")
screen.onkeypress(l_paddle.paddle_up, "w")
screen.onkeypress(l_paddle.paddle_down, "s")

while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    #detect collision with a wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    #collision with the right paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
    #check if r_player missed
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_scored()
        scoreboard.score_refresh()

    #check if l_player missed
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_scored()
        scoreboard.score_refresh()




screen.exitonclick()