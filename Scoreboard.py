import time
from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 60,"normal")
class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update()

    def update(self):
        self.clear()
        self.goto(-80,200)
        self.write(self.l_score, font=FONT,align=ALIGNMENT)
        self.goto(80, 200)
        self.write(self.r_score, font=FONT, align=ALIGNMENT)

    def l_point(self):
        self.l_score += 1
        if self.l_score > self.r_score:
            self.goto(0,150)
            self.write("Player 1 is Winning", font=("Courier", 20, "normal"), align=ALIGNMENT)
            time.sleep(1)
        self.update()

    def r_point(self):
        self.r_score += 1
        if self.r_score > self.l_score:
            self.goto(0,150)
            self.write("Player 2 is Winning", font=("Courier", 20, "normal"), align=ALIGNMENT)
            time.sleep(1)
        self.update()
