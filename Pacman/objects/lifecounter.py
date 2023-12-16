import pyray


class LifeDrawer:
    def __init__(self):
        self.life = []
        self.count_life = 3
        filename = 'pictures/heart.png'
        image = pyray.load_image(filename)
        self.texture = pyray.load_texture_from_image(image)
        for i in range(self.count_life):
            self.life.append([self.texture, 25 + 50 * i, 680,pyray.WHITE])


    def draw(self, count_life=3):
        self.count_life = count_life
        for i in range(self.count_life):
            pyray.draw_texture(self.life[i][0], self.life[i][1], self.life[i][2], self.life[i][3])
