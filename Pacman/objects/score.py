import pyray


class ScoreDrawer:
    def __init__(self, count_point, x, y):
        super().__init__()
        self.rec = pyray.Rectangle(x, y, 0, 0)
        self.text = "Current count points: {}".format(count_point)

    def draw(self):
        pyray.draw_text(self.text, int(self.rec.x), int(self.rec.y), 25, pyray.WHITE)
