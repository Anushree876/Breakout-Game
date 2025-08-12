from turtle import Turtle
import random
START_SPEED=5
COLORS=['#219C90','#F5DD61','#EE4E4E']
class Bricks():
    def __init__(self):
        self.bricks=[]
        self.speed=START_SPEED


    def create_bricks(self,rows,cols):
        start_x=-220
        start_y=150

        for row in range(rows):
            for col in range(cols):
                new_brick=Turtle("square")
                new_brick.penup()
                new_brick.shapesize(1,2.5)
                if row == 0 or row == 1 :
                    new_brick.color(COLORS[0])
                elif row == 2 or row == 3:
                    new_brick.color(COLORS[1])
                elif row==4 or row==5:
                    new_brick.color(COLORS[2])
                x=start_x + col * 60
                y=start_y - row * 40
                new_brick.goto(x,y)
                self.bricks.append(new_brick)

    # def move_bricks(self):
    #     while
    #         for brick in self.bricks:



brick=Bricks()

