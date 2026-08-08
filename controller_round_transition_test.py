import os
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtWidgets import QApplication

from controller import Controller
from sector_type import SectorType
from wheel_sector import WheelSector


class TestRoundTransitionOnLastSpin(unittest.TestCase):
    """Uses a real Controller with real Qt widgets to verify that landing on
    LOSE_TURN, FREE_SPIN, or BANKRUPT on the last spin (counter 30) of round 1
    schedules a 3s delay before automatically switching to the round
    transition page (stackedWidget index 3)."""

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.controller = Controller()

        self.active_player = Mock()
        self.active_player.get_name.return_value = "Alice"
        self.active_player.get_score.return_value = 100
        self.active_player.get_token.return_value = 2

        self.game_board = Mock()
        self.game_board.get_category_names.return_value = [
            f"Cat{i}" for i in range(1, 7)
        ]

        self.session = Mock()
        self.session.get_active_player.return_value = self.active_player
        self.session.get_spin_counter.return_value = 30
        self.session.get_round_counter.return_value = 1
        self.session.get_active_game_board.return_value = self.game_board
        self.controller.session = self.session

        # start from a page other than round_transition, so the assertion
        # actually proves the switch happened rather than being a no-op
        self.controller.main_ui.stackedWidget.setCurrentIndex(0)

    def _run_deferred_transition(self, sector):
        with patch("controller.QTimer.singleShot") as mock_single_shot:
            self.controller.handle_spin_result(sector)

            mock_single_shot.assert_called_once()
            delay_ms, callback = mock_single_shot.call_args[0]
            self.assertEqual(delay_ms, 3000)

        # the page should NOT have switched yet, only after the deferred callback runs
        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 0)

        callback()

    def test_lose_turn_switches_to_round_transition_after_3s(self):
        sector = WheelSector(
            label="Lose Turn",
            sec_type=SectorType.LOSE_TURN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 3)

    def test_lose_turn_ignores_available_tokens_on_last_spin(self):
        self.active_player.get_token.return_value = 3
        sector = WheelSector(
            label="Lose Turn",
            sec_type=SectorType.LOSE_TURN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.controller.prompt_redeem.isVisible()
        self.assertFalse(self.controller.prompt_redeem.isVisible())
        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 3)

    def test_free_spin_switches_to_round_transition_after_3s(self):
        sector = WheelSector(
            label="Free Spin",
            sec_type=SectorType.FREE_SPIN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 3)

    def test_bankrupt_switches_to_round_transition_after_3s(self):
        sector = WheelSector(
            label="Bankrupt",
            sec_type=SectorType.BANKRUPT,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 3)


class TestEndPageOnLastSpin(unittest.TestCase):
    """Uses a real Controller with real Qt widgets to verify that landing on
    LOSE_TURN, FREE_SPIN, or BANKRUPT on the last spin (counter 30) of round 2
    schedules a 3s delay before automatically switching to the end page
    (stackedWidget index 4)."""

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.controller = Controller()

        self.active_player = Mock()
        self.active_player.get_name.return_value = "Alice"
        self.active_player.get_score.return_value = 100
        self.active_player.get_token.return_value = 2

        self.winner = Mock()
        self.winner.get_name.return_value = "Alice"
        self.winner.get_score.return_value = 1200

        self.session = Mock()
        self.session.get_active_player.return_value = self.active_player
        self.session.get_spin_counter.return_value = 30
        self.session.get_round_counter.return_value = 2
        self.session.calculate_winner.return_value = [self.winner]
        self.controller.session = self.session

        # start from a page other than end_page, so the assertion actually
        # proves the switch happened rather than being a no-op
        self.controller.main_ui.stackedWidget.setCurrentIndex(0)

    def _run_deferred_transition(self, sector):
        with patch("controller.QTimer.singleShot") as mock_single_shot:
            self.controller.handle_spin_result(sector)

            mock_single_shot.assert_called_once()
            delay_ms, callback = mock_single_shot.call_args[0]
            self.assertEqual(delay_ms, 3000)

        # the page should NOT have switched yet, only after the deferred callback runs
        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 0)

        callback()

    def test_lose_turn_switches_to_end_page_after_3s(self):
        sector = WheelSector(
            label="Lose Turn",
            sec_type=SectorType.LOSE_TURN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 4)

    def test_lose_turn_ignores_available_tokens_on_last_spin(self):
        self.active_player.get_token.return_value = 3
        sector = WheelSector(
            label="Lose Turn",
            sec_type=SectorType.LOSE_TURN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertFalse(self.controller.prompt_redeem.isVisible())
        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 4)

    def test_free_spin_switches_to_end_page_after_3s(self):
        sector = WheelSector(
            label="Free Spin",
            sec_type=SectorType.FREE_SPIN,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 4)

    def test_bankrupt_switches_to_end_page_after_3s(self):
        sector = WheelSector(
            label="Bankrupt",
            sec_type=SectorType.BANKRUPT,
            start_degree=0,
            end_degree=30,
        )

        self._run_deferred_transition(sector)

        self.assertEqual(self.controller.main_ui.stackedWidget.currentIndex(), 4)


if __name__ == "__main__":
    unittest.main()
