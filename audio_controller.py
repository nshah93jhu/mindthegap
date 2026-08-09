from PyQt5.QtCore import QUrl
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent, QMediaPlaylist


class AudioPlayer:
    def __init__(self):
        self.playlist = QMediaPlaylist()
        self.playlist.setPlaybackMode(QMediaPlaylist.Loop)
        self.game_music = QMediaPlayer()
        self.game_sound_effect = QMediaPlayer()

        # Audio File Paths
        self.file_path_game_music = "audio_files/main_game_music.mp3"
        self.file_path_spin = "audio_files/spin-sound_ext_1.mp3"
        self.file_path_winner = "audio_files/announce-winner_1.mp3"
        self.file_path_correct = "audio_files/correct-answer_1.mp3"
        self.file_path_incorrect = "audio_files/wrong-answer_1.mp3"
        self.file_path_gain_token = "audio_files/token-gained_1.mp3"
        self.file_path_spend_token = "audio_files/token-lost_1.mp3"

    def main_audio(self):
        url = QUrl.fromLocalFile(self.file_path_game_music)
        self.playlist.addMedia(QMediaContent(url))
        self.game_music.setPlaylist(self.playlist)
        self.game_music.setVolume(25)  # Volume range: 0 - 100
        self.game_music.play()

    def play_music(self):
        self.game_music.play()

    def toggle_music(self):
        if self.game_music.state() == QMediaPlayer.PlayingState:
            self.game_music.pause()
        else:
            self.game_music.play()

    def spin_audio(self):
        url = QUrl.fromLocalFile(self.file_path_spin)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()

    def stop_spin_audio(self):
        self.game_sound_effect.stop()

    def winner_audio(self):
        url = QUrl.fromLocalFile(self.file_path_winner)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()

    def correct_audio(self):
        url = QUrl.fromLocalFile(self.file_path_correct)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()

    def incorrect_audio(self):
        url = QUrl.fromLocalFile(self.file_path_incorrect)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()

    def gain_token(self):
        url = QUrl.fromLocalFile(self.file_path_gain_token)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()

    def spend_token(self):
        url = QUrl.fromLocalFile(self.file_path_spend_token)
        self.game_sound_effect.setMedia(QMediaContent(url))
        self.game_sound_effect.setVolume(25)  # Volume range: 0 - 100
        self.game_sound_effect.play()
