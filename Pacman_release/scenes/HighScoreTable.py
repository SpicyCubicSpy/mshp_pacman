class HighscoreTable:
    def __init__(self):
        self.players = []
        self.results = []

        with (open("highscore.txt", "r") as file):
            for i in range(10):
                s = file.readline()
                j = 0
                name = ""

                while s[j] != " ":
                    name += s[j]
                    j += 1

                self.players.append(name)
                self.results.append(int(s[j:]))

    def print_(self):
        for i in range(1, 11):
            print(str(self.players[i - 1]) + " набрал " + str(self.results[i - 1]) + " очков!")

    def add_score(self, name, score):
        name = name.replace(" ", "_")
        pos = 0

        for i in range(9, -1, -1):
            if score > self.results[i]:
                pos = i

        if pos != 0:
            self.results.insert(pos, score)
            self.players.insert(pos, name)

            self.results.pop(-1)
            self.players.pop(-1)

            file = open('highscore.txt', 'w')
            file.close()

            with open("highscore.txt", "w") as file:
                for i in range(10):
                    file.write(self.players[i] + " " + str(self.results[i]))
                    file.write("\n")
