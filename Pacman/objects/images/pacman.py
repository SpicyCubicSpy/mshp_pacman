import pyray
from raylib import colors


class Pacman:
    def __init__(self, x, y, width, height, speed):
        self.rec = pyray.Rectangle(x, y, width, height)

        self.shift_vertical = speed
        self.shift_horizontal = speed

        self.color = colors.YELLOW

        self.starting_parameters = {"coordinates": [x, y], "shifts": [0, 0]}

    def reset(self):
        self.rec.x = self.starting_parameters["coordinates"][0]
        self.rec.y = self.starting_parameters["coordinates"][1]

        self.shift_vertical = self.starting_parameters["shifts"][0]
        self.shift_horizontal = self.starting_parameters["shifts"][0]

    def draw(self):
        pyray.draw_rectangle(int(self.rec.x), int(self.rec.y), int(self.rec.width), int(self.rec.height), self.color)

    def horizontal_move(self, oriental=1):
        self.rec.x += self.shift_horizontal * oriental

    def vertical_move(self, oriental=1):
        self.rec.y += self.shift_vertical * oriental
