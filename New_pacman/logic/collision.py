import pyray


def check_around(person, arrey):
    start_coordinate = [65, 86]
    around = []

    number_cell_y_person = int(int((person.rec.x - (person.rec.x % 28)) - start_coordinate[0]) // 28 + 1)
    number_cell_x_person = int(int((person.rec.y - (person.rec.y % 28)) - start_coordinate[1]) // 28 + 1)

    around.append(arrey[number_cell_x_person + 1][number_cell_y_person])
    around.append(arrey[number_cell_x_person - 1][number_cell_y_person])
    around.append(arrey[number_cell_x_person][number_cell_y_person + 1])
    around.append(arrey[number_cell_x_person][number_cell_y_person - 1])

    return around


def collide_with_wall(person, cell_around, move):
    if pyray.check_collision_recs(person, cell_around[move].rec) and cell_around[move].form == 1:
        return True
    else:
        return False


def collide_with_seeds(person, seeds_around, move):
    if seeds_around[move] == 0:
        return False
    radius = seeds_around[move].radius
    center = pyray.Vector2(seeds_around[move].rec.x + radius, (seeds_around[move].rec.y + radius))

    if pyray.check_collision_circle_rec(center, radius, person) and seeds_around[move].status:
        seeds_around[move].change_status()
        return True
    else:
        return False
