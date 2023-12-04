def check_around(pacman, field):
    start_coordinate = [65, 86]
    cell_around = []

    number_cell_x_pacman = int(int((pacman.rec.x % 28) - start_coordinate[0]) // 28 + 2)
    number_cell_y_pacman = int(int((pacman.rec.x % 28) - start_coordinate[1]) // 28)

    cell_around.append(field[number_cell_x_pacman + 1][number_cell_y_pacman])
    cell_around.append(field[number_cell_x_pacman - 1][number_cell_y_pacman])
    cell_around.append(field[number_cell_x_pacman][number_cell_y_pacman + 1])
    cell_around.append(field[number_cell_x_pacman][number_cell_y_pacman - 1])
