import turtle

import settings



class ScoreBoard:

    def __init__(self, leftPlayer, rightPlayer):
        self.scoreBoard = turtle.Turtle()

        settings.Settings.apply_settings(
            self.scoreBoard,
            shape="square",
            stretch_wid=1,
            stretch_len=1,
            color="white"
        )

        self.scoreBoard.hideturtle()

        self.scoreBoard_attributes(0,260)

        self.scoreBoardUpdate(leftPlayer, rightPlayer)

    def scoreBoard_attributes(self, x, y):
        self.scoreBoard.goto(x, y)

    def scoreBoardUpdate(self, leftPlayer, rightPlayer):
        self.scoreBoard.clear()
        self.scoreBoard.write("Left Player : {}     Right Player : {}".format(leftPlayer.paddle.score, rightPlayer.paddle.score), align= "center", font = ("courier", 24,  "normal" ))