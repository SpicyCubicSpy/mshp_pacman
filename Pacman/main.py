from logic.field import *
from objects.field import *
from objects.images.pacman import *
from scenes.game import *
from objects.score import *


def move(pacman, active_key):
    match active_key:
        case 87:
            pacman.vertical_move(-1)
        case 83:
            pacman.vertical_move()
        case 65:
            pacman.horizontal_move(-1)
        case 68:
            pacman.horizontal_move()
 

def main():
    pyray.init_window(700, 739, "Pac-man")
    pyray.set_target_fps(120)  # FPS

    active_key = 0
    f = list(open('fielder.txt', 'r').read().split('\n'))

    score = ScoreDrawer(25, 0, 0)

    field = Fielder(f, 28)
    field_draw = FieldDrawer(field.field)

    pacman = Pacman(345, 394, 28, 28, 0.75)

    game_scene = GameScene(pacman, field.field)

    while not pyray.window_should_close():
        pyray.begin_drawing()

        field_draw.draw()

        game_scene.draw_seeds()
        score.draw()

        key_pressed = pyray.get_key_pressed()

        if key_pressed != 0:
            active_key = key_pressed

        move(pacman, active_key)

        pacman.draw()

        pyray.clear_background(colors.BLACK)
        pyray.end_drawing()

    pyray.close_window()


if __name__ == '__main__':
    main()
