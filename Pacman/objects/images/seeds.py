import pyray
import raylib
from raylib import colors


class Seed:
    def __init__(self, x, y):
        self.rec = pyray.Rectangle(x, y, 0, 0)

        self.weight = 10
        self.radius = 6

        self.color = colors.WHITE
        self.status = True

    def draw(self):
        pyray.draw_circle(int(self.rec.x), int(self.rec.y), self.radius, self.color)

    def change_status(self):
        self.status = False
        self.color = colors.BLACK


class Energizer(Seed):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.weight = 50
        self.radius = 10
