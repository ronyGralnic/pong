
from Paddle import  Paddle
from Ball import Ball
from windowGame import WindowGame



# A pong game!


if __name__ == "__main__":



    leftPaddle = Paddle(-350,0)
    rightPaddle = Paddle(350,0)

    gameWindow = WindowGame(leftPaddle,rightPaddle)

    currBall = Ball(0,0)

    # every game and its main loop:

    gameWindow.listen(leftPaddle, "w", "s")
    gameWindow.listen(rightPaddle, "Up", "Down")

    gameIsOn = True
    while gameIsOn:
        # for each iteration at the start: lets update the screen:
        gameWindow.update()

        #move the ball
        currBall.move(leftPaddle, rightPaddle, scoreBoard= gameWindow.scoreBoard)













