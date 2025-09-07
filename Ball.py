import turtle
import settings
import Paddle

class Ball:
    def __init__(self, x, y):
        self.ball = turtle.Turtle()

        # apply settings (using the Settings class from settings.py)
        settings.Settings.apply_settings(
            self.ball,
            shape="circle",
            stretch_wid=1,
            stretch_len=1,
            color="white"
        )

        self.ball.numPixelMoveHorizon = 0
        self.ball.numPixelMoveVertical = 0

        # place paddle on screen
        self.ball_attributes(x, y)

    def ball_attributes(self, x, y):
        self.ball.goto(x, y)

        # initial movement speed
        self.ball.numPixelMoveHorizon = 0.5
        self.ball.numPixelMoveVertical = 0.5

    def move(self, leftPaddle, rightPaddle, scoreBoard):
        # move ball
        self.ball.setx(self.ball.xcor() + self.ball.numPixelMoveHorizon)
        self.ball.sety(self.ball.ycor() + self.ball.numPixelMoveVertical)

        # bounce off top
        if self.ball.ycor() > 290:
            self.ball.sety(290)
            self.ball.numPixelMoveVertical *= -1

        # bounce off bottom
        if self.ball.ycor() < -290:
            self.ball.sety(-290)
            self.ball.numPixelMoveVertical *= -1

        if self.ball.xcor() > 390:
            self.ball.goto(0,0)
            self.ball.numPixelMoveHorizon *= -1
            rightPaddle.paddle.score += 1
            scoreBoard.scoreBoardUpdate(leftPlayer= leftPaddle, rightPlayer= rightPaddle)

        if self.ball.xcor() < -390:
            self.ball.goto(0,0)
            self.ball.numPixelMoveHorizon *= -1
            leftPaddle.paddle.score+=1
            scoreBoard.scoreBoardUpdate(leftPlayer= leftPaddle, rightPlayer= rightPaddle)


        if self.ball.xcor() > 340 and self.ball.xcor() < 350 and self.ball.ycor() + 40 and self.ball.ycor() > rightPaddle.paddle.ycor() -50:
            self.ball.setx(340)
            self.ball.numPixelMoveHorizon *= -1

        if self.ball.xcor() < -340 and self.ball.xcor() > -350 and self.ball.ycor() + 40 and self.ball.ycor() > leftPaddle.paddle.ycor() -50:
            self.ball.setx(-340)
            self.ball.numPixelMoveHorizon *= -1
