class LifeCounter:
    def __init__(self):
        self.count_life = 3

    def add(self):
        self.count_life += 1
    
    def remove(self):
        self.count_life -= 1
