from turtle import Screen,Turtle
from bricks import Bricks
from racket import Racket
from ball import Ball
from scoreboard import Scoreboard
import time

game_on=True


screen=Screen()
screen.tracer(0)
screen.setup(width=800,height=600)

screen.title('Breakout')
screen.bgcolor('#021526')


bricks=Bricks()
racket=Racket()
ball=Ball()
scoreboard=Scoreboard()

bricks.create_bricks(5,8)

screen.listen()
screen.onkey(racket.move_left,"Left")
screen.onkey(racket.move_right,"Right")


while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()



    for brick in bricks.bricks:
        if ball.distance(brick) < 30:
            print("Collision detected with brick!")
            brick.hideturtle()
            bricks.bricks.remove(brick)
            ball.bounce_y()
            scoreboard.update_score()
            scoreboard.reset()
            break



    if ball.xcor()<=-380 or ball.xcor()>=380:
        ball.bounce_x()
    if ball.distance(racket)<40 and ball.ycor()< -200:
        ball.bounce_y()

    if ball.ycor()>=200  :
        ball.bounce_y()

    if ball.ycor()<-320:
        racket.reset_racket()
        ball.reset_position()
        scoreboard.lives -= 1
        scoreboard.write_score()


    if len(bricks.bricks)==0:
        bricks.create_bricks(5,8)
        ball.move_speed*=0.9

    if scoreboard.lives == 0:
        scoreboard.game_over()
        game_on=False










screen.mainloop()