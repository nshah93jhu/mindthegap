import os
import unittest
from unittest.mock import Mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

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

        self.question = Mock()
        self.question.get_question_text.return_value = "What is the capital of France?"
        self.question.get_correct_answer_text.return_value = "Paris"
        self.question.get_incorrect_answer_1.return_value = "London"
        self.question.get_incorrect_answer_2.return_value = "Berlin"
        self.question.get_score_value.return_value = 200
        self.question.is_scored.return_value = True

        self.timer = Mock()
        self.board = Mock()
        self.board.get_question.return_value = self.question

        self.controller.session.get_active_game_board.return_value = self.board
        self.controller.session.get_timer.return_value = self.timer
        self.controller.session.get_active_question.return_value = self.question

        self.active_player = Mock()
        self.active_player.get_name.return_value = "Alice"
        self.active_player.get_token.return_value = 2
        self.controller.session.get_active_player.return_value = self.active_player

        self.controller.question_ui.question = Mock()
        self.controller.question_ui.choice1 = Mock()
        self.controller.question_ui.choice2 = Mock()
        self.controller.question_ui.choice3 = Mock()
        self.controller.answer_ui.result = Mock()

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
        self.controller.question_ui.question.setText.assert_called_once_with(
            "What is the capital of France?"
        )
        self.controller.question_ui.choice1.setText.assert_called_once_with("Paris")
        self.controller.question_ui.choice2.setText.assert_called_once_with("London")
        self.controller.question_ui.choice3.setText.assert_called_once_with("Berlin")
        self.controller.main_game.hide.assert_called_once()
        self.controller.question_prompt.show.assert_called_once()

    def test_submit_answer_scores_answer_and_shows_result(self):
        self.controller.question_ui.choice1.isChecked.return_value = True
        self.controller.question_ui.choice1.text.return_value = "Paris"

        self.controller.submit_answer("Paris")

        self.question.set_response.assert_called_once_with("Paris")
        self.controller.session.update_score.assert_called_once_with()
        self.controller.answer_ui.result.setText.assert_called_once_with(
            "Alice\nCorrect! +$200"
        )
        self.controller.answer_result.show.assert_called_once()
        self.controller.session.set_state.assert_called_once_with(GameState.TURN_ENDED)

    def test_prompt_redeem_token_shows_prompt_when_player_has_tokens(self):
        self.question.is_scored.return_value = False

        self.controller.prompt_redeem_token()

        self.controller.prompt_redeem_ui.prompt_redeem_label.setText.assert_called_once_with(
            "Alice has 2 tokens. Do you want to redeem?"
        )
        self.controller.prompt_redeem.show.assert_called_once()

    def test_prompt_redeem_token_does_not_show_prompt_without_tokens(self):
        self.active_player.get_token.return_value = 0
        self.question.is_scored.return_value = False

        self.controller.prompt_redeem_token()

        self.controller.prompt_redeem.show.assert_not_called()

    def test_redeem_token_returns_true_for_yes_selection(self):
        self.controller.prompt_redeem_ui.yes_button.isChecked.return_value = True

        result = self.controller.redeem_token()

        self.active_player.update_token.assert_called_once_with(-1)
        self.controller.prompt_redeem.hide.assert_called_once()
        self.assertTrue(result)

    def test_redeem_token_returns_false_for_no_selection(self):
        self.controller.prompt_redeem_ui.no_button.isChecked.return_value = True

        result = self.controller.redeem_token()

        self.active_player.update_token.assert_not_called()
        self.controller.prompt_redeem.hide.assert_called_once()
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
