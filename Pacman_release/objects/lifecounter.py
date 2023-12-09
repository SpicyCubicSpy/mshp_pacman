import pyray


class LifeDrawer:
    def __init__(self):
        self.life = []
        self.count_life = 3

        for i in range(self.count_life):
            self.life.append([40 + 50 * i, 700, 15, pyray.RED])

    def draw(self, count_life=3):
        self.count_life = count_life

        for i in range(self.count_life):
            pyray.draw_circle(self.life[i][0], self.life[i][1], self.life[i][2], self.life[i][3])
