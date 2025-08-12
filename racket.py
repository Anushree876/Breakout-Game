from turtle import Turtle

class Racket(Turtle):
    def __init__(self):
        super().__init__()

        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(1,5)
        self.goto(0,-270)

    def move_left(self):
        new_x= self.xcor() - 100
        self.goto(new_x,self.ycor())

    def move_right(self):
        new_x= self.xcor() + 100
        self.goto(new_x,self.ycor())

    def reset_racket(self):
        self.goto(0,-270)