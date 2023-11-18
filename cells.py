class Cell:
    def __init__(self, index):
        self.index = index
        if index == 1:
            self.colour = "BLUE"
        elif index == 2:
            self.colour = "RED"
        else:
            self.colour = "BLACK"
