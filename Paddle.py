import turtle
import settings

class Paddle:
    def __init__(self, x, y):
        # create paddle turtle
        self.paddle = turtle.Turtle()

        # apply settings (using the Settings class from settings.py)
        settings.Settings.apply_settings(
            self.paddle,
            shape="square",
            stretch_wid=5,
            stretch_len=1,
            color="white"
        )
        self.paddle.score =0

        # place paddle on screen
        self.paddle_attributes(x, y)

    def paddle_attributes(self, x, y):
        self.paddle.goto(x, y)

        self.paddle.score = 0

    def up(self):

        currY = self.paddle.ycor()
        #Y increase as we go up
        #Y decrease as we go down

        currY += 20
        self.paddle.sety(currY)

    def down(self):

        currY = self.paddle.ycor()
        #Y increase as we go up
        #Y decrease as we go down

        currY -= 20
        self.paddle.sety(currY)


