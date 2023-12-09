from logic.field import *
from logic.collision import *
from logic.score import *
from logic.lifecounter import *
from objects.field import *
from objects.images.pacman import *
from objects.score import *
from objects.lifecounter import *
from objects.ghosts.ghost import *
from objects.cherry import *
from scenes.game import *
from scenes.settings import *
import pyray


def game_scene_on_activate(pacman, ghost, life_count, score, cherry):
    ghost.reset()
    pacman.reset()
    cherry.reset()
    life_count.count_life = 3
    score.count_points = 0


def menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_exit_geometry, scene_changed, scene_index, seeds):
    if pyray.gui_button(scene_0_button_new_geometry, 'New game'):
        scene_changed = True
        scene_index = 1
        seeds.reset()

    if pyray.gui_button(scene_0_button_exit_geometry, 'Exit'):
        pyray.close_window()
        exit(0)

    return scene_changed, scene_index


def game_scene_process_event(scene_changed, scene_index, count_point, count_life):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    if count_point >= 2120:
        scene_changed = True
        scene_index = 2

    if count_life == 0:
        scene_changed = True
        scene_index = 3

    return scene_changed, scene_index


def win_scene_process_event(scene_changed, scene_index):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    return scene_changed, scene_index


def game_over_scene_process_event(scene_changed, scene_index):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    return scene_changed, scene_index


def game_scene_process_draw(field_draw, game_scene, pacman, ghost, score_draw, count_points, cherry):
    field_draw.draw()
    game_scene.draw_seeds()
    cherry.draw()

    pacman.draw()
    ghost.draw()

    score_draw.draw(count_points)


def win_draw():
    pyray.draw_text("Your win!\n(pressed escape)", 200, 350, 45, colors.GREEN)


def game_over_draw():
    pyray.draw_text("Your Lose!\n(pressed escape)", 175, 350, 45, colors.RED)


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

    life_count = LifeCounter()
    life_draw = LifeDrawer()

    cherry = Cherry(settings.coordinates_cherry[0], settings.coordinates_cherry[1])
    cherry.activate()

    ghost = InkyGhost(345, 282)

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

            game_scene_on_activate(pacman, ghost, life_count, score, cherry)

        if not scene_changed:
            if scene_index == 0:
                scene_changed, scene_index = menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_exit_geometry, scene_changed, scene_index, game_scene)
            elif scene_index == 1:
                scene_changed, scene_index = game_scene_process_event(scene_changed, scene_index, score.count_points, life_count.count_life)
            elif scene_index == 2:
                scene_changed, scene_index = win_scene_process_event(scene_changed, scene_index)
            elif scene_index == 3:
                scene_changed, scene_index = game_over_scene_process_event(scene_changed, scene_index)

        if not scene_changed:
            if scene_index == 1:
                pacman.move(active_key, cell_around, seeds_around, score)
                ghost.step(pacman)
                cherry.logic(pacman.rec, score)

                if pyray.check_collision_recs(ghost.rec, pacman.rec):
                    life_count.remove()
                    pacman.reset()
                    ghost.reset()

        if not scene_changed:
            pyray.begin_drawing()
            pyray.clear_background(colors.BLACK)

            if scene_index == 0:
                pyray.draw_text("PAC-MAN", 213, 100, 60, pyray.WHITE)
            elif scene_index == 1:
                game_scene_process_draw(field_draw, game_scene, pacman, ghost, score_draw, score.count_points, cherry)
                life_draw.draw(life_count.count_life)
            elif scene_index == 2:
                win_draw()
            elif scene_index == 3:
                game_over_draw()

            pyray.end_drawing()

    pyray.close_window()
    exit(0)


if __name__ == '__main__':
    main()
