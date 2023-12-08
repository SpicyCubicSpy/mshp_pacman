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
        self.motion_time_beg = datetime.datetime.now()
        self.tdelta = datetime.timedelta(seconds = 5)

    def logic(self):
        motion_now = datetime.datetime.now()
        if motion_now - self.motion_time_beg >= self.tdelta:
            self.displays = False
        else:
            self.displays = True

    def draw(self):
        if self.displays:
            pyray.draw_circle(self.x, self.y, self.rad, self.color)
        else:
            pass

    def hide(self):
        self.displays = False

    def show(self):
        self.displays = False
        self.motion_time_beg = datetime.datetime.now()