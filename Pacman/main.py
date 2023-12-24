from logic.field import *
from logic.score import *
from logic.lifecounter import *
from objects.field import *
from objects.images.pacman import *
from objects.score import *
from objects.lifecounter import *
from objects.ghosts.ghost import *
from objects.cherry import *
from objects.music import *
from scenes.game import *
from scenes.settings import *
from scenes.achievement import *
import pyray


def game_scene_on_activate(pacman, ghosts, life_count, score, cherry):
    for ghost in ghosts:
        ghost.reset()
    pacman.reset()
    cherry.reset()
    life_count.count_life = 3
    score.count_points = 0


def menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_score_table_geometry, scene_0_button_exit_geometry, scene_changed, scene_index, seeds, sound):
    if pyray.gui_button(scene_0_button_new_geometry, 'New game'):
        scene_changed = True
        scene_index = 1
        seeds.reset()
        sound.play_start_game()

    if pyray.gui_button(scene_0_button_score_table_geometry, 'Table of score'):
        scene_changed = True
        scene_index = 4

    if pyray.gui_button(scene_0_button_exit_geometry, 'Exit'):
        pyray.close_window()
        exit(0)

    return scene_changed, scene_index


def game_scene_process_event(scene_changed, scene_index, count_point, count_life, achievement):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    if count_point >= 2120:
        scene_changed = True
        scene_index = 2

        if count_life == 3:
            achievement[0].change_status()
            achievement[1].change_status()
        else:
            achievement[0].change_status()

    if count_life == 0:
        scene_changed = True
        scene_index = 3

        achievement[2].change_status()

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


def achievements_scene_process_event(scene_changed, scene_index):
    if pyray.is_key_down(pyray.KeyboardKey.KEY_ESCAPE):
        scene_changed = True
        scene_index = 0

    return scene_changed, scene_index


def game_scene_process_draw(field_draw, game_scene, pacman, ghosts, score_draw, count_points, cherry):
    field_draw.draw()
    game_scene.draw_seeds()
    cherry.draw()

    pacman.draw()
    for ghost in ghosts:
        ghost.draw()

    score_draw.draw(count_points)


def win_draw(sound):
    pyray.draw_text("You`r win!:)", 225, 275, 45, colors.GREEN)
    pyray.draw_text("(pressed escape)", 155, 325, 45, colors.GREEN)
    sound.play_win()


def game_over_draw():
    pyray.draw_text("You`r Lose!:(", 225, 275, 45, colors.RED)
    pyray.draw_text("(pressed escape)", 155, 325, 45, colors.RED)


def pacman_and_seed(pacman, seeds, sound):
    for i in range(21):
        for j in range(21):
            if seeds[i][j] != 0:
                center = pyray.Vector2(seeds[i][j].rec.x + seeds[i][j].radius,
                                       seeds[i][j].rec.y + seeds[i][j].radius)

                if pyray.check_collision_circle_rec(center, seeds[i][j].radius, pacman.rec) and seeds[i][j].status:
                    sound.play_seed_eat()
                    return True

    return False


def achievements_draw(achievements):
    for i in range(0, 3):
        if achievements[i].status:
            pyray.draw_text('Getting', 50, 35 + i * 150, 25, colors.GREEN)
            pyray.draw_text(achievements[i].name, 50, 75 + i * 150, 35, colors.WHITE)
            pyray.draw_text(achievements[i].description, 50, 115 + i * 150, 25, colors.WHITE)
        else:
            pyray.draw_text('Not getting', 50, 35 + i * 150, 25, colors.RED)
            pyray.draw_text(achievements[i].name, 50, 75 + i * 150, 35, colors.WHITE)
            pyray.draw_text(achievements[i].description, 50, 115 + i * 150, 25, colors.WHITE)


def main():
    settings = Settings()

    # окно
    pyray.init_window(settings.width, settings.height, "Pac-man")
    pyray.set_target_fps(settings.fps)  # FPS
    pyray.init_audio_device()

    pyray.set_exit_key(pyray.KeyboardKey.KEY_F8)

    # кнопки
    scene_0_button_new_geometry = pyray.Rectangle(settings.width / 2 - 50, settings.height / 2 - 85, 100, 50)
    scene_0_button_exit_geometry = pyray.Rectangle(settings.width / 2 - 50, settings.height / 2 + 85, 100, 50)
    scene_0_button_score_table_geometry = pyray.Rectangle(settings.width / 2 - 50, settings.height / 2, 100, 50)

    # сцены
    scene_changed = settings.scene_changed
    scene_index = settings.scene_index

    # жизни
    life_count = LifeCounter()
    life_draw = LifeDrawer()

    # вишенка
    cherry = Cherry(settings.coordinates_cherry[0], settings.coordinates_cherry[1])
    cherry.activate()

    # призрак
    ghosts = list()
    ghosts.append(InkyGhost(345, 282))
    ghosts.append(ClydeGhost(345, 282))

    active_key = 0

    # счёт
    score = ScoreCounter()
    score_draw = ScoreDrawer(settings.start_coordinates_text_score[0], settings.start_coordinates_text_score[1])

    # достижения
    achievements = [Achievement(0), Achievement(1), Achievement(2)]

    # пакман
    pacman = Pacman(settings.start_coordinates_pacman[0], settings.start_coordinates_pacman[1], settings.pacman_size, settings.pacman_size, settings.pacman_speed)

    # поле
    f = list(open(settings.name_file, 'r').read().split('\n'))
    field = Fielder(f, settings.cell_size)
    field_draw = FieldDrawer(field.field)

    # класс игры
    game_scene = GameScene(pacman, field.field)

    sound = Sound()

    while not pyray.window_should_close():
        key_pressed = pyray.get_key_pressed()

        if key_pressed != 0:
            active_key = key_pressed

        if scene_changed:
            scene_changed = False

            game_scene_on_activate(pacman, ghosts, life_count, score, cherry)

        if not scene_changed:
            if scene_index == 0:
                scene_changed, scene_index = menu_scene_process_event(scene_0_button_new_geometry, scene_0_button_score_table_geometry, scene_0_button_exit_geometry, scene_changed, scene_index, game_scene, sound)
            elif scene_index == 1:
                scene_changed, scene_index = game_scene_process_event(scene_changed, scene_index, score.count_points, life_count.count_life, achievements)
            elif scene_index == 2:
                scene_changed, scene_index = win_scene_process_event(scene_changed, scene_index)
            elif scene_index == 3:
                scene_changed, scene_index = game_over_scene_process_event(scene_changed, scene_index)
            elif scene_index == 4:
                scene_changed, scene_index = achievements_scene_process_event(scene_changed, scene_index)

        if not scene_changed:
            if scene_index == 1:
                for ghost in ghosts:
                    ghost.step(pacman)
                    if pyray.check_collision_recs(ghost.rec, pacman.rec):  # призрак и пакмен
                        life_count.remove()
                        pacman.reset()
                        for gh in ghosts:
                            gh.reset()
                        sound.play_death()
                if pyray.check_collision_recs(cherry.rec, pacman.rec) and cherry.displays:
                    sound.play_cherry()
                if pacman_and_seed(pacman, game_scene.seeds, sound):
                    sound.play_seed_eat()
                    print("colision_true")
                cherry.logic(pacman.rec, score)
                if pacman.move(active_key, field.field, game_scene.seeds, score):
                    sound.play_seed_eat()

        if not scene_changed:
            pyray.begin_drawing()
            pyray.clear_background(colors.BLACK)

            if scene_index == 0:
                pyray.draw_text("PAC-MAN", 213, 100, 60, pyray.WHITE)
            elif scene_index == 1:
                game_scene_process_draw(field_draw, game_scene, pacman, ghosts, score_draw, score.count_points, cherry)
                life_draw.draw(life_count.count_life)
            elif scene_index == 2:
                win_draw(sound)
            elif scene_index == 3:
                sound.play_lose()
                game_over_draw()
            elif scene_index == 4:
                achievements_draw(achievements)

            pyray.end_drawing()

    pyray.close_window()
    exit(0)


if __name__ == '__main__':
    main()
