import  turtle
from ScoreBoard import ScoreBoard

class WindowGame:

    def __init__(self, leftPlayer, rightPlayer):

        # window creation:
        self.separateWindow = turtle.Screen()

        self.displaySettings()

        self.scoreBoard = ScoreBoard(leftPlayer, rightPlayer)






    def displaySettings(self):
        # window Name:
        self.separateWindow.title("pong game")

        # window bacground color:
        self.separateWindow.bgcolor("azure3")

        # windos size: (0,0) at the center!
        self.separateWindow.setup(width=800, height=600)

        # turning off auto-updating our window
        self.separateWindow.tracer(0)

        self.separateWindow.listen()



    def update(self):
        self.separateWindow.update()

    def listen(self, paddle,keyUp, keyDown ):
        self.separateWindow.listen()

        self.separateWindow.onkeypress(paddle.up,keyUp)
        self.separateWindow.onkeypress(paddle.down,keyDown)


