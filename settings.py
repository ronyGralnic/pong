

# settings.py
class Settings:
    @staticmethod
    def apply_settings(paddle, shape="square", stretch_wid=5, stretch_len=1, color="white"):
        """Apply visual settings to a turtle object (paddle, ball, etc.)."""
        paddle.speed(0)  # fastest animation
        paddle.shape(shape)
        paddle.color(color)
        paddle.shapesize(stretch_wid=stretch_wid, stretch_len=stretch_len)
        paddle.penup()
