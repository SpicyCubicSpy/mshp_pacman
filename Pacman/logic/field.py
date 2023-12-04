from objects.images.cells import *


class Fielder:
    def __init__(self, file, cell_size):
        self.file = file

        self.field = []

        self.start_coordinates = [65, 86]
        self.size_cell = cell_size

        for i in range(len(file)):
            line = []

            for j in range(len(file[0])):
                cell_x_position = self.start_coordinates[0] + self.size_cell * j
                cell_y_position = self.start_coordinates[1] + self.size_cell * i

                match self.file[i][j]:
                    case '0':
                        line.append(Cell(0, cell_x_position, cell_y_position, self.size_cell))
                    case '#':
                        line.append(Cell(1, cell_x_position, cell_y_position, self.size_cell))
                    case '@':
                        line.append(Cell(2, cell_x_position, cell_y_position, self.size_cell))
                    case '<':
                        line.append(Cell(3, cell_x_position, cell_y_position, self.size_cell))
                    case '-':
                        line.append(Cell(4, cell_x_position, cell_y_position, self.size_cell))
                    case '!':
                        line.append(Cell(5, cell_x_position, cell_y_position, self.size_cell))
                    case 'O':
                        line.append(Cell(6, cell_x_position, cell_y_position, self.size_cell))

            self.field.append(line)
