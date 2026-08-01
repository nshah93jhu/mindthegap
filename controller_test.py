import os
import sys
import types
import unittest
from unittest.mock import Mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

# Provide minimal PyQt5 stubs so controller can be imported without PyQt5 installed.
if "PyQt5" not in sys.modules:
    pyqt5 = types.ModuleType("PyQt5")
    qtwidgets = types.ModuleType("PyQt5.QtWidgets")
    qtcore = types.ModuleType("PyQt5.QtCore")
    qtgui = types.ModuleType("PyQt5.QtGui")

    qtwidgets.QApplication = object
    qtwidgets.QDialog = object
    qtwidgets.QLabel = object
    qtwidgets.QRadioButton = object
    qtwidgets.QPushButton = object
    qtwidgets.QButtonGroup = object
    qtwidgets.QWidget = object
    qtwidgets.QGraphicsRotation = object

    qtcore.Qt = types.SimpleNamespace(AlignCenter=0)
    qtcore.QRect = object
    qtcore.QCoreApplication = types.SimpleNamespace(translate=lambda *args: args[2])
    qtcore.QMetaObject = types.SimpleNamespace(connectSlotsByName=lambda *args: None)
    qtcore.QPropertyAnimation = object
    qtcore.QEasingCurve = object
    qtcore.QTimer = object
    qtcore.QElapsedTimer = object

    qtgui.QTransform = object
    qtgui.QPainter = object
    qtgui.QColor = object
    qtgui.QPen = object
    qtgui.QFont = object

    sys.modules["PyQt5"] = pyqt5
    sys.modules["PyQt5.QtWidgets"] = qtwidgets
    sys.modules["PyQt5.QtCore"] = qtcore
    sys.modules["PyQt5.QtGui"] = qtgui

# Stub the wheel_widget module used by main_window.
if "wheel_widget" not in sys.modules:
    wheel_widget = types.ModuleType("wheel_widget")
    wheel_widget.WheelWidget = type("WheelWidget", (), {})
    sys.modules["wheel_widget"] = wheel_widget

# Stub backend modules imported by controller.
for module_name, class_names in {
    "database_manager": ["DatabaseManager"],
    "session": ["Session"],
    "player": ["Player"],
    "game_board": ["GameBoard"],
    "category": ["Category"],
    "question": [],
    "timer": ["Timer"],
}.items():
    if module_name not in sys.modules:
        module = types.ModuleType(module_name)
        for class_name in class_names:
            setattr(module, class_name, type(class_name, (), {}))
        sys.modules[module_name] = module

from controller import Controller
from game_state import GameState


class TestControllerQuestionFlow(unittest.TestCase):
    def setUp(self):
        self.controller = Controller.__new__(Controller)
        self.controller.session = Mock()
        self.controller.question_ui = Mock()
        self.controller.answer_ui = Mock()
        self.controller.answer_result = Mock()
        self.controller.main_game = Mock()
        self.controller.question_prompt = Mock()
        self.controller.prompt_redeem = Mock()
        self.controller.prompt_redeem_ui = Mock()
        self.controller.prompt_redeem_ui.prompt_redeem_label = Mock()
        self.controller.prompt_redeem_ui.yes_button = Mock()
        self.controller.prompt_redeem_ui.no_button = Mock()
        self.controller.main_ui = Mock()
        self.controller.main_ui.buttonGroup_questions.buttons.return_value = []
        self.controller.main_ui.buttonGroup_categories.buttons.return_value = []
        self.controller.countdown_timer = Mock()

        self.question = Mock()
        self.question.get_question_text.return_value = "What is the capital of France?"
        self.question.get_correct_answer_text.return_value = "Paris"
        self.question.get_incorrect_answer_1.return_value = "London"
        self.question.get_incorrect_answer_2.return_value = "Berlin"
        self.question.get_score_value.return_value = 200
        self.question.get_category_name.return_value = "General Knowledge"
        self.question.is_scored.return_value = True

        self.timer = Mock()
        self.timer.remain_time.return_value = 30000
        self.board = Mock()
        self.board.get_question.return_value = self.question

        self.controller.session.get_active_game_board.return_value = self.board
        self.controller.session.get_timer.return_value = self.timer
        self.controller.session.get_active_question.return_value = self.question
        self.controller.session.get_round_counter.return_value = 3

        self.active_player = Mock()
        self.active_player.get_name.return_value = "Alice"
        self.active_player.get_token.return_value = 2
        self.active_player.get_score.return_value = 1200
        self.controller.session.get_active_player.return_value = self.active_player

        self.controller.question_ui.question = Mock()
        self.controller.question_ui.choice1 = Mock()
        self.controller.question_ui.choice2 = Mock()
        self.controller.question_ui.choice3 = Mock()
        self.controller.question_ui.player_info = Mock()
        self.controller.question_ui.score_and_round = Mock()
        self.controller.answer_ui.result = Mock()
        self.controller.answer_ui.score_and_round = Mock()

    def test_select_question_sets_active_question_and_updates_ui(self):
        self.controller.select_question(category_id=1, score=200)

        self.controller.session.set_active_question.assert_called_once_with(
            self.question
        )
        self.question.mark_used.assert_called_once()
        self.timer.start_timer.assert_called_once()
        self.controller.session.set_state.assert_called_once_with(
            GameState.WAITING_FOR_ANSWER
        )
        self.controller.question_ui.question.setWordWrap.assert_called_once_with(True)
        self.controller.question_ui.question.setAlignment.assert_called_once()
        self.controller.question_ui.question.setText.assert_called_once_with(
            "What is the capital of France?"
        )
        self.controller.question_ui.choice1.setText.assert_called_once_with("Paris")
        self.controller.question_ui.choice2.setText.assert_called_once_with("London")
        self.controller.question_ui.choice3.setText.assert_called_once_with("Berlin")
        self.controller.question_ui.player_info.setText.assert_called_once_with(
            "Player: Alice in Category: General Knowledge"
        )
        self.controller.question_ui.score_and_round.setText.assert_called_once_with(
            "Score: 1200     Token available: 2  Round 3"
        )
        self.controller.main_game.hide.assert_called_once()
        self.controller.question_prompt.show.assert_called_once()

    def test_submit_answer_correct_answer_shows_correct_result_without_redeem(self):
        self.question.is_scored.return_value = True
        self.active_player.get_token.return_value = 0
        self.controller.prompt_redeem_token = Mock()

        self.controller.submit_answer("Paris")

        self.question.set_response.assert_called_once_with("Paris")
        self.timer.stop.assert_called_once()
        self.controller.session.update_score.assert_called_once_with()
        self.controller.answer_ui.result.setText.assert_called_once_with(
            "Alice\nCorrect! +$200"
        )
        self.controller.answer_ui.score_and_round.setText.assert_called_once_with(
            "Score: 1200    Token available: 0  in Round 3"
        )
        self.controller.question_prompt.hide.assert_called_once()
        self.controller.answer_result.show.assert_called_once()
        self.controller.session.set_state.assert_called_once_with(GameState.TURN_ENDED)
        self.controller.prompt_redeem_token.assert_not_called()

    def test_submit_answer_wrong_answer_prompts_redeem_when_tokens_available(self):
        self.question.is_scored.return_value = False
        self.active_player.get_token.return_value = 1
        self.controller.prompt_redeem_token = Mock()

        self.controller.submit_answer("London")

        self.question.set_response.assert_called_once_with("London")
        self.question.is_scored.assert_called_once_with(self.timer)
        self.controller.answer_ui.result.setText.assert_called_once_with(
            "Alice\nIncorrect! -$200"
        )
        self.controller.prompt_redeem_token.assert_called_once()

    def test_prompt_redeem_token_shows_prompt_with_player_token_count(self):
        self.controller.prompt_redeem_token()

        self.controller.prompt_redeem_ui.prompt_redeem_label.setText.assert_called_once_with(
            "Alice has 2 token(s). Redeem one to spin again?"
        )
        self.controller.prompt_redeem_ui.yes_button.setChecked.assert_called_once_with(
            False
        )
        self.controller.prompt_redeem_ui.no_button.setChecked.assert_called_once_with(
            False
        )
        self.controller.prompt_redeem.show.assert_called_once()

    def test_redeem_token_yes_selected_updates_token_and_returns_true(self):
        self.controller.prompt_redeem_ui.yes_button.isChecked.return_value = True
        self.controller.prompt_redeem_ui.no_button.isChecked.return_value = False
        self.active_player.get_token.return_value = 1

        result = self.controller.redeem_token()

        self.controller.prompt_redeem.hide.assert_called_once()
        self.active_player.update_token.assert_called_once_with(-1)
        self.controller.session.set_state.assert_called_once_with(
            GameState.WAITING_FOR_SPIN
        )
        self.controller.answer_result.hide.assert_called_once()
        self.controller.question_prompt.hide.assert_called_once()
        self.controller.main_game.show.assert_called_once()
        self.assertTrue(result)

    def test_redeem_token_no_selected_switches_player_and_returns_false(self):
        self.controller.prompt_redeem_ui.yes_button.isChecked.return_value = False
        self.controller.prompt_redeem_ui.no_button.isChecked.return_value = True

        result = self.controller.redeem_token()

        self.controller.session.switch_player.assert_called_once()
        self.controller.session.set_state.assert_called_once_with(
            GameState.WAITING_FOR_SPIN
        )
        self.controller.answer_result.hide.assert_called_once()
        self.controller.question_prompt.hide.assert_called_once()
        self.controller.main_game.show.assert_called_once()
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
