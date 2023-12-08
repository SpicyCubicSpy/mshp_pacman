import raylib
from raylib import colors
from logic.collision import *


class Pacman:
    def __init__(self, x, y, width, height, speed):
        self.rec = pyray.Rectangle(x, y, width, height)

        self.shift_vertical = speed
        self.shift_horizontal = speed

        self.color = colors.YELLOW

        self.starting_parameters = {"coordinates": [x, y], "shifts": [speed, speed]}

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

    def move(self, active_key, cell_around, seeds_around, score):
        match active_key:
            case 87:
                if collide_with_wall(self.rec, cell_around, 1):
                    return
                else:
                    self.vertical_move(-1)

                    if collide_with_seeds(self.rec, seeds_around, 1):
                        score.add(seeds_around[1].weight)

            case 83:
                if collide_with_wall(self.rec, cell_around, 0):
                    return
                else:
                    self.vertical_move()

                    if collide_with_seeds(self.rec, seeds_around, 0):
                        score.add(seeds_around[0].weight)

            case 65:
                if collide_with_wall(self.rec, cell_around, 3):
                    return
                else:
                    self.horizontal_move(-1)

                    if collide_with_seeds(self.rec, seeds_around, 3):
                        score.add(seeds_around[3].weight)

            case 68:
                if collide_with_wall(self.rec, cell_around, 2):
                    return
                else:
                    self.horizontal_move()

                    if collide_with_seeds(self.rec, seeds_around, 2):
                        score.add(seeds_around[2].weight)
