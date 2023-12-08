from logic.field import *
from logic.collision import *
from logic.score import *
from objects.field import *
from objects.images.pacman import *
from objects.score import *
from scenes.game import *
from scenes.settings import *
import pyray


def game_scene_on_activate(pacman):
    pacman.reset()


def menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_exit_geometry, scene_changed, scene_index):
    if pyray.gui_button(scene_0_button_new_geometry, 'New game'):
        scene_changed = True
        scene_index = 1

    if pyray.gui_button(scene_0_button_exit_geometry, 'Exit'):
        pyray.close_window()
        exit(0)

    return scene_changed, scene_index


def game_scene_process_event(scene_changed, scene_index):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    return scene_changed, scene_index


def game_scene_process_draw(field_draw, game_scene, pacman, score_draw, count_points):
    field_draw.draw()
    game_scene.draw_seeds()

    pacman.draw()
    score_draw.draw(count_points)


def move(pacman, active_key, cell_around, seeds_around, score):
    match active_key:
        case 87:
            if collide_with_wall(pacman, cell_around, 1):
                return
            else:
                pacman.vertical_move(-1)

                if collide_with_seeds(pacman, seeds_around, 1):
                    score.add(seeds_around[1].weight)

        case 83:
            if collide_with_wall(pacman, cell_around, 0):
                return
            else:
                pacman.vertical_move()

                if collide_with_seeds(pacman, seeds_around, 0):
                    score.add(seeds_around[0].weight)
        case 65:
            if collide_with_wall(pacman, cell_around, 3):
                return
            else:
                pacman.horizontal_move(-1)

                if collide_with_seeds(pacman, seeds_around, 3):
                    score.add(seeds_around[3].weight)
        case 68:
            if collide_with_wall(pacman, cell_around, 2):
                return
            else:
                pacman.horizontal_move()

                if collide_with_seeds(pacman, seeds_around, 2):
                    score.add(seeds_around[2].weight)


def main():
    settings = Settings()

    pyray.init_window(settings.width, settings.height, "Pac-man")
    pyray.set_target_fps(settings.fps)  # FPS

    pyray.set_exit_key(pyray.KeyboardKey.KEY_F8)

    scene_0_button_new_geometry = pyray.Rectangle(settings.width / 2 - 50, settings.height / 2 - 100, 100, 50)
    scene_0_button_exit_geometry = pyray.Rectangle(settings.width / 2 - 50, settings.height / 2, 100, 50)

    scene_changed = settings.scene_changed
    scene_index = settings.scene_index

    active_key = 0
    f = list(open(settings.name_file, 'r').read().split('\n'))

    # рекорд
    score = ScoreCounter()
    score_draw = ScoreDrawer(settings.start_coordinates_text_score[0], settings.start_coordinates_text_score[1])

    # пакман
    pacman = Pacman(settings.start_coordinates_pacman[0], settings.start_coordinates_pacman[1], settings.pacman_size, settings.pacman_size, settings.pacman_speed)

    # поле
    field = Fielder(f, settings.cell_size)
    field_draw = FieldDrawer(field.field)

    # класс игры
    game_scene = GameScene(pacman, field.field)

    while not pyray.window_should_close():
        cell_around = check_around(pacman, field.field)
        seeds_around = check_around(pacman, game_scene.seeds)

        key_pressed = pyray.get_key_pressed()

        if key_pressed != 0:
            active_key = key_pressed

        if scene_changed:
            scene_changed = False

            game_scene_on_activate(pacman)

        if not scene_changed:
            if scene_index == 0:
                scene_changed, scene_index = menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_exit_geometry, scene_changed, scene_index)
            elif scene_index == 1:
                scene_changed, scene_index = game_scene_process_event(scene_changed, scene_index)

        if not scene_changed:
            if scene_index == 1:
                pacman.move(active_key, cell_around, seeds_around, score)

        if not scene_changed:
            pyray.begin_drawing()
            pyray.clear_background(colors.BLACK)

            if scene_index == 0:
                pass
            elif scene_index == 1:
                game_scene_process_draw(field_draw, game_scene, pacman, score_draw, score.count_points)

            pyray.end_drawing()

        # cell_around = check_around(pacman, field.field)
        # seeds_around = check_around(pacman, game_scene.seeds)
        #
        # key_pressed = pyray.get_key_pressed()
        #
        # if key_pressed != 0:
        #     active_key = key_pressed
        #
        #
        #
        # move(pacman, active_key, cell_around, seeds_around, score)
        #
        # pyray.begin_drawing()
        # field_draw.draw()
        # game_scene.draw_seeds()
        #
        # pacman.draw()
        # score_draw.draw(score.count_points)
        #
        # pyray.clear_background(colors.BLACK)
        # pyray.end_drawing()

    pyray.close_window()
    exit(0)


if __name__ == '__main__':
    main()
