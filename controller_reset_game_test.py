import os
import unittest
from unittest.mock import Mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtWidgets import QApplication

from controller import Controller


class TestPlayAgainButtonResetGameConnection(unittest.TestCase):
    """Uses a real Controller with real Qt widgets to verify play_again_button
    is actually wired to reset_game and that reset_game restores the expected
    default state, instead of mocking main_ui like controller_test.py does."""

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.controller = Controller()

    def test_play_again_button_click_invokes_reset_game(self):
        self.controller.reset_game = Mock()

        self.controller.main_ui.play_again_button.click()

        self.controller.reset_game.assert_called_once()

    def test_play_again_button_click_resets_game_state(self):
        self.controller.session = object()
        self.controller._pending_sector = object()
        self.controller.single_mode = True
        self.controller.start_game_ui.harry_potter_button.setChecked(True)
        self.controller.start_game_ui.multi_player_button.setChecked(True)
        self.controller.start_game_ui.player1_input.setText("Alice")

        self.controller.main_ui.play_again_button.click()

        self.assertIsNone(self.controller.session)
        self.assertIsNone(self.controller._pending_sector)
        self.assertFalse(self.controller.single_mode)
        self.assertFalse(self.controller.start_game_ui.harry_potter_button.isChecked())
        self.assertFalse(self.controller.start_game_ui.multi_player_button.isChecked())
        self.assertEqual(self.controller.start_game_ui.player1_input.text(), "")
        self.assertTrue(self.controller.start_game_dialog.isVisible())


if __name__ == "__main__":
    unittest.main()
