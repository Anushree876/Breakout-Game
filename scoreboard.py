from turtle import Turtle
with open("data.txt","r") as high_data:
    HIGH_SCORE=high_data.read()
    HIGH_SCORE=int(HIGH_SCORE)
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.penup()
        self.score=0
        self.high_score = HIGH_SCORE
        self.lives=3

        self.write_score()


    def write_score(self):
        self.clear()

        life_x=-350
        for life in range(self.lives):
            self.goto(life_x,250)
            self.write("🏐",align="center",font=("Lucida Console",30,"normal"))
            life_x += 50

        self.goto(100, 260)
        self.write(f" Score:{self.score}   High Score:{self.high_score}",align="center",font=("Lucida Console",20,"normal"))
    def reset(self):
        if self.score > self.high_score:
            self.high_score=self.score
            with open("data.txt","w") as high_data:
                high_data.write(f"{self.high_score}")
            # self.score=0
            self.write_score()
    def update_score(self):
        self.score+=100
        self.write_score()

    def game_over(self):
        self.goto(0,0)
        self.color("#D10363")
        self.write(f"GAME  OVER" , align='center',font=("Lucida Console",80,"bold"))




# score=Scoreboard()
print(HIGH_SCORE)