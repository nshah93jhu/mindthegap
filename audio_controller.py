import os
import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent, QMediaPlaylist

# Audio files live alongside this module, so resolve them from here rather
# than the process's current working directory (which varies depending on
# how the app is launched and previously caused silent playback failures).
def _resource_path(relative_path: str) -> str:
    """Return the absolute path to a resource, works for dev and PyInstaller."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)

AUDIO_DIR = _resource_path("audio_files")


class AudioPlayer:
    def __init__(self):
        self.playlist = QMediaPlaylist()
        self.playlist.setPlaybackMode(QMediaPlaylist.Loop)
        self.game_music = QMediaPlayer()
        self.game_sound_effect = QMediaPlayer()
        self.game_music.error.connect(self._log_error(self.game_music))
        self.game_sound_effect.error.connect(self._log_error(self.game_sound_effect))

        # Audio File Paths
        self.file_path_game_music = os.path.join(AUDIO_DIR, "main_game_music.mp3")
        self.file_path_spin = os.path.join(AUDIO_DIR, "spin-sound_ext_1.mp3")
        self.file_path_winner = os.path.join(AUDIO_DIR, "announce-winner_1.mp3")
        self.file_path_correct = os.path.join(AUDIO_DIR, "correct-answer_1.mp3")
        self.file_path_incorrect = os.path.join(AUDIO_DIR, "wrong-answer_1.mp3")
        self.file_path_gain_token = os.path.join(AUDIO_DIR, "token-gained_1.mp3")
        self.file_path_spend_token = os.path.join(AUDIO_DIR, "token-lost_1.mp3")

    @staticmethod
    def _log_error(player):
        # QMediaPlayer fails silently by default; surface errors so playback
        # issues (missing codec/backend, bad path, etc.) are visible.
        def handler(_):
            print(f"[AudioPlayer] playback error: {player.errorString()}")

        return handler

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
