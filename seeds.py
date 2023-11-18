class Seed:
    def __init__(self, x, y):
        self.weight = 10
        self.x = x
        self.y = y
        self.radius = 10
        self.color = colors.YELLOW

    def draw(self):
        pyray.draw_circle(self.x, self.y, self.radius, self.color)

class Energizer(Seed):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.weight = 50
        self.radius = 20
        self.color = colors.YELLOW