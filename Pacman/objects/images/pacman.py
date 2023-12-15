import pyray
import raylib
from raylib import colors
#from logic.collision import *


class Pacman:
    def __init__(self, x, y, width, height, speed):
        self.rec = pyray.Rectangle(x, y, width, height)
        self.speed = speed

        self.color = colors.YELLOW

        self.starting_parameters = {"coordinates": [x, y], "shift": speed}

    def reset(self):
        self.rec.x = self.starting_parameters["coordinates"][0]
        self.rec.y = self.starting_parameters["coordinates"][1]

        self.speed = self.starting_parameters["shift"]

    def draw(self):
        pyray.draw_rectangle(int(self.rec.x), int(self.rec.y), int(self.rec.width), int(self.rec.height), self.color)

    def horizontal_move(self, oriental=1):
        self.rec.x += self.speed * oriental

    def vertical_move(self, oriental=1):
        self.rec.y += self.speed * oriental

    def collision(self, field, move):
        size = 24
        rec = 0

        if move == 0:
            rec = pyray.Rectangle(self.rec.x, self.rec.y + 0.5, size, size)
        elif move == 1:
            rec = pyray.Rectangle(self.rec.x, self.rec.y - 0.5, size, size)
        elif move == 2:
            rec = pyray.Rectangle(self.rec.x + 0.5, self.rec.y, size, size)
        elif move == 3:
            rec = pyray.Rectangle(self.rec.x - 0.5, self.rec.y, size, size)

        for i in range(21):
            for j in range(21):
                if pyray.check_collision_recs(rec, field[i][j].rec) and field[i][j].form == 1:
                    return True

        return False

    def collide_with_seeds(self, seeds, score):
        for i in range(21):
            for j in range(21):
                if seeds[i][j] != 0:
                    center = pyray.Vector2(seeds[i][j].rec.x + seeds[i][j].radius, seeds[i][j].rec.y + seeds[i][j].radius)

                    if pyray.check_collision_circle_rec(center, seeds[i][j].radius, self.rec) and seeds[i][j].status:
                        score.add(seeds[i][j].weight)
                        seeds[i][j].change_status()

                        return True

        return False

    def move(self, active_key, field, seeds, score):
        match active_key:
            case 87:
                if self.collision(field, 1):
                    return

                self.vertical_move(-1)

                self.collide_with_seeds(seeds, score)

            case 83:
                if self.collision(field, 0):
                    return

                self.vertical_move()

                self.collide_with_seeds(seeds, score)

            case 65:
                if self.collision(field, 3):
                    return

                self.horizontal_move(-1)

                self.collide_with_seeds(seeds, score)

            case 68:
                if self.collision(field, 2):
                    return

                self.horizontal_move()

                self.collide_with_seeds(seeds, score)
