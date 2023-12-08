import pyray


class FieldDrawer:
    def __init__(self, field):
        self.field = field

    def draw(self):
        for i in range(len(self.field)):
            for j in range(len(self.field[0])):
                cell_x_position = int(self.field[i][j].rec.x)
                cell_y_position = int(self.field[i][j].rec.y)

                cell_width = int(self.field[i][j].rec.width)
                cell_height = int(self.field[i][j].rec.height)

                cell_color = self.field[i][j].color

                pyray.draw_rectangle(cell_x_position, cell_y_position, cell_width, cell_height, cell_color)
