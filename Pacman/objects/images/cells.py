import pyray
from raylib import colors


class Cell:
    def __init__(self, form, x, y, size):
        self.form = form

        self.rec = pyray.Rectangle(x, y, size, size)

        self.color = colors.BLACK

        match self.form:
            case 1:
                self.color = colors.DARKBLUE
            case 2:
                self.color = colors.RED
            case _:
                self.color = colors.BLACK
