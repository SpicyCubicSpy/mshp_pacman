import pyray
from raylib import colors


class Seed:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.weight = 10
        self.radius = 5

        self.color = colors.WHITE
        self.status = True

    def draw(self):
        pyray.draw_circle(self.x, self.y, self.radius, self.color)

    def change_status(self):
        self.status = False


class Energizer(Seed):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.weight = 50
        self.radius = 10
