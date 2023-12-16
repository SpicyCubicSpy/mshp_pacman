import datetime
import pyray
from raylib import colors


class Cherry:
    def __init__(self, x, y, displays=False):
        self.x = x
        self.y = y
        self.displays = displays
        self.color = colors.RED
        self.rad = 7
        self.status = True
        self.rec = pyray.Rectangle(x, y, 14, 14)
        self.last_motion = datetime.datetime.now()
        self.tdelta_act = datetime.timedelta(seconds=5)
        self.tdelta_inact = datetime.timedelta(seconds=3)
        self.start = [x, y]
        filename = 'pictures/cherry.png'
        image = pyray.load_image(filename)
        self.texture = pyray.load_texture_from_image(image)
        self.rec = pyray.Rectangle(x, y, self.texture.width, self.texture.height)

    def reset(self):
        self.x = self.start[0]
        self.y = self.start[1]
        self.rec = pyray.Rectangle(self.x, self.y, 14, 14)
        self.last_motion = datetime.datetime.now()
        self.tdelta_act = datetime.timedelta(seconds=5)
        self.tdelta_inact = datetime.timedelta(seconds=3)
        self.displays = False
        self.status = True

    def collision(self, pacman_rec, score):
        if pyray.check_collision_recs(self.rec, pacman_rec) and self.displays:
            self.hide()
            self.last_motion = datetime.datetime.now()
            self.hide()
            self.status = False
            score.add(100)

    def logic(self, pacman_rec, score):
        if self.status:
            self.collision(pacman_rec, score)
            motion_now = datetime.datetime.now()
            if self.displays:
                tdelta = self.tdelta_act
            else:
                tdelta = self.tdelta_inact

            if motion_now - self.last_motion >= tdelta:
                self.displays = False if self.displays else True
                self.last_motion = motion_now
            else:
                pass

    def draw(self):
        if self.displays:
            pyray.draw_texture(self.texture, int(self.rec.x), int(self.rec.y), colors.WHITE)
        else:
            pass

    def hide(self):
        self.displays = False
        self.last_motion = datetime.datetime.now()

    def activate(self):
        self.displays = False
        self.last_motion = datetime.datetime.now()
