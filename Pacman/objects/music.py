import pyray


class Sound:
    def __init__(self):
        self.sound_lib = {
            "start_game": pyray.load_sound("sounds/pacman_start_game_with_coin.mp3"),
            "seed_eat": pyray.load_sound("sounds/dots.wav"),
            "cherry": pyray.load_sound("sounds/pacman_eatfruit.wav"),
            "death": pyray.load_sound("sounds/pacman_death.wav"),
            "energizer": pyray.load_sound("sounds/pacman_energizer.wav"),
            "win": pyray.load_sound("sounds/pacman_win_old.wav"),
            "lose": pyray.load_sound("sounds/lose.mp3")
        }

    def play_start_game(self):
        pyray.play_sound(self.sound_lib["start_game"])

    def play_seed_eat(self):
        pyray.play_sound(self.sound_lib["seed_eat"])

    def play_energizer(self):
        pyray.play_sound(self.sound_lib["energizer"])

    def play_cherry(self):
        pyray.play_sound(self.sound_lib["cherry"])

    def play_death(self):
        pyray.play_sound(self.sound_lib["death"])

    def play_win(self):
        pyray.play_sound(self.sound_lib["win"])

    def play_lose(self):
        pyray.play_sound(self.sound_lib["lose"])
