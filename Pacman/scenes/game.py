import pyray
from objects.images.seeds import *


class GameScene:
    def __init__(self, pacman, field):
        self.pacman = pacman
        self.field = field

    def draw_seeds(self):
        for i in range(len(self.field)):
            for j in range(len(self.field[0])):
                if self.field[i][j].form == 0:
                    seed_x_position = int(self.field[i][j].rec.x) + 14
                    seed_y_position = int(self.field[i][j].rec.y) + 14

                    seed = Seed(seed_x_position, seed_y_position)

                    seed_radius = int(seed.radius)

                    seed_color = seed.color

                    pyray.draw_circle(seed_x_position, seed_y_position, seed_radius, seed_color)
                elif self.field[i][j].form == 6:
                    energizer_x_position = int(self.field[i][j].rec.x) + 14
                    energizer_y_position = int(self.field[i][j].rec.y) + 14

                    energizer = Energizer(energizer_x_position, energizer_y_position)

                    energizer_radius = int(energizer.radius)

                    energizer_color = energizer.color

                    pyray.draw_circle(energizer_x_position, energizer_y_position, energizer_radius, energizer_color)

    def process_additional_logic(self):
        pyray.check_collision_recs()
