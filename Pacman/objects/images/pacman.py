import pyray
import datetime
from raylib import colors


class Pacman:
    def __init__(self, x, y, width, height, speed):
        self.rec = pyray.Rectangle(x, y, width, height)
        self.speed = speed
        self.width = width
        self.height = height

        self.color = colors.YELLOW

        self.starting_parameters = {"coordinates": [x, y], "shift": speed}

        self.arr_textur = list()
        self.condition = 0
        self.condition_buf = 0
        self.last_motion = datetime.datetime.now()
        self.tdelta_act = datetime.timedelta(milliseconds=50)
        self.rotation = 90
        for i in range(3):
            tmp = list()
            for j in range(4):
                filename = f'pictures/pacman_{i}_{j}.png'
                image = pyray.load_image(filename)
                texture = pyray.load_texture_from_image(image)
                tmp.append(texture)
            self.arr_textur.append(tmp)
        self.texture = self.arr_textur[2][3]
        self.rec_draw = pyray.Rectangle(x, y, self.texture.width, self.texture.height)

    def reset(self):
        self.rec.x = self.starting_parameters["coordinates"][0]
        self.rec.y = self.starting_parameters["coordinates"][1]

        self.speed = self.starting_parameters["shift"]

    def draw(self):
        pyray.draw_texture(self.texture, int(self.rec.x), int(self.rec.y),
                           colors.WHITE)

    def change_condition(self, vect):
        now = datetime.datetime.now()
        if self.condition == 0:
            self.condition_buf = 1
        elif self.condition == 2:
            self.condition_buf = -1
        if now - self.last_motion > self.tdelta_act:
            self.condition += self.condition_buf
            self.last_motion = datetime.datetime.now()
        else:
            pass
        self.texture = self.arr_textur[self.condition][vect]

    def horizontal_move(self, oriental=1):
        self.rec.x += self.speed * oriental

    def vertical_move(self, oriental=1):
        self.rec.y += self.speed * oriental

    def collision(self, field, move):
        size = 22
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
                    center = pyray.Vector2(seeds[i][j].rec.x + seeds[i][j].radius,
                                           seeds[i][j].rec.y + seeds[i][j].radius)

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
                self.change_condition(3)

                self.vertical_move(-1)
                return self.collide_with_seeds(seeds, score)

            case 83:
                if self.collision(field, 0):
                    return

                self.change_condition(2)
                self.vertical_move()
                return self.collide_with_seeds(seeds, score)

            case 65:
                if self.collision(field, 3):
                    return

                self.change_condition(1)

                if pyray.check_collision_recs(self.rec, field[9][0].rec):
                    self.rec.x += (20 * 28)

                self.horizontal_move(-1)
                return self.collide_with_seeds(seeds, score)

            case 68:
                if self.collision(field, 2):
                    return

                self.change_condition(0)

                if pyray.check_collision_recs(self.rec, field[9][20].rec):
                    self.rec.x -= (20 * 28)

                self.horizontal_move()
                return self.collide_with_seeds(seeds, score)
