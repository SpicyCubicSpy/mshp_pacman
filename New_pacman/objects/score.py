import pyray


class ScoreDrawer:
    def __init__(self, x, y):
        super().__init__()
        self.rec = pyray.Rectangle(x, y, 0, 0)
        self.count_point = 0
        self.text = ""

    def draw(self, count_point=0):
        self.count_point = count_point
        self.text = "Current count points: {}".format(self.count_point)
        pyray.draw_text(self.text, int(self.rec.x), int(self.rec.y), 25, pyray.WHITE)
