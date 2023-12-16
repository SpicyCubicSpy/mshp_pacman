import pyray
import random
from raylib import colors
from objects.images.routs import *

route = Routes()


def take_num(person):
    start_coordinate = [65, 86]

    number_cell_y_person = int(int((person.rec.x + - (person.rec.x % 28)) - start_coordinate[0]) // 28 + 1)
    number_cell_x_person = int(int((person.rec.y + - (person.rec.y % 28)) - start_coordinate[1]) // 28 + 1)

    return (number_cell_y_person + 1) * (number_cell_x_person + 1)


class Ghost:
    def __init__(self, x, y, width=28, height=28, speed=1.0, color=colors.WHITE):
        self.x = x
        self.y = y
        self.rec = pyray.Rectangle(x - width//2, y + height//2, width, height)
        self.width = width
        self.height = height
        self.speed = speed
        self.vect_x = 0
        self.vect_y = self.speed
        self.color = color
        self.len = 0
        self.it = -1
        self.glob_it = -1
        self.arr_route = list()
        self.start = [x, y]
        self.arr_textur = list()

    def reset(self):
        self.x = self.start[0]
        self.y = self.start[1]
        self.rec = pyray.Rectangle(self.x - 14, self.y + 14, self.width, self.height)
        self.len = 0
        self.it = -1
        self.glob_it = -1
        self.vect_x = 0
        self.vect_y = self.speed

    def logic(self, pacman):
        if self.len <= 0 and self.it == self.glob_it:
            r = take_num(self)
            arr = route.routes[take_num(self)]
            t = random.randint(0, len(arr) - 1)
            self.arr_route = arr[t]
            self.glob_it = len(arr[t])
            self.it = 0
        if self.len <= 0:
            self.len = 28 * self.arr_route[self.it]
            match self.arr_route[self.it + 1]:
                case 'r':
                    self.vect_x = self.speed
                    self.vect_y = 0
                    self.texture = self.arr_textur[0]
                case 'l':
                    self.vect_x = self.speed * (-1)
                    self.vect_y = 0
                    self.texture = self.arr_textur[1]
                case 'd':
                    self.vect_x = 0
                    self.vect_y = self.speed
                    self.texture = self.arr_textur[2]
                case 'u':
                    self.vect_x = 0
                    self.vect_y = self.speed * (-1)
                    self.texture = self.arr_textur[3]
            self.it += 2
        if pyray.check_collision_recs(self.rec, pacman.rec):
            pass

    def draw(self):
        pyray.draw_texture(self.texture, int(self.rec.x) + self.width // 2, int(self.rec.y) - self.width // 2,
                           colors.WHITE)

    def step(self, pacman):
        self.logic(pacman)
        self.x += self.vect_x
        self.y += self.vect_y
        self.len -= abs(self.vect_x + self.vect_y)
        self.rec = pyray.Rectangle(self.x - 14, self.y + 14, self.width, self.height)
        if self.len < 0:
            if self.vect_x == 0:
                if self.vect_y < 0:
                    self.y -= self.len
                else:
                    self.y += self.len
            else:
                if self.vect_x < 0:
                    self.x -= self.len
                else:
                    self.x += self.len

        self.draw()


class BlinkyGhost(Ghost):
    def __init__(self, x, y, width=25, height=25, speed=1.25):
        super().__init__(x, y, width, height, speed, colors.RED)


class PinkyGhost(Ghost):
    def __init__(self, x, y, width=25, height=25, speed=1.25):
        super().__init__(x, y, width, height, speed, colors.PINK)


class InkyGhost(Ghost):
    def __init__(self, x, y, width=28, height=28, speed=1.25):
        super().__init__(x, y, width, height, speed, colors.SKYBLUE)
        for i in range(4):
            filename = f'pictures/inky_ghost_{i}.png'
            image = pyray.load_image(filename)
            texture = pyray.load_texture_from_image(image)
            self.arr_textur.append(texture)
        self.texture = self.arr_textur[2]
        self.rec_draw = pyray.Rectangle(x, y, self.texture.width, self.texture.height)


class ClydeGhost(Ghost):
    def __init__(self, x, y, width=28, height=28, speed=1.25):
        super().__init__(x, y, width, height, speed, colors.ORANGE)
        for i in range(4):
            filename = f'pictures/blinkyghost_{i}.png'
            image = pyray.load_image(filename)
            texture = pyray.load_texture_from_image(image)
            self.arr_textur.append(texture)
        self.texture = self.arr_textur[2]
