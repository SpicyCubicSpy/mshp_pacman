class Achievement:
    def __init__(self, index):
        self.index = index
        self.file = []
        self.status = False
        self.name = ''
        self.description = ''

        with (open("scenes\\achievements_status.txt", "r") as file):
            self.file = file.readlines()

            line = list(self.file[self.index].split())

            self.name = line[0].replace('_', ' ')
            self.description = line[1].replace('_', ' ')

            file.close()

    def change_status(self):
        self.status = True
