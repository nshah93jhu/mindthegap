import unittest

from session import Session
from game_state import GameState


class MockPlayer:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score
        self.score_updates = []

    def get_score(self):
        return self.score

    def update_score(self, value):
        self.score_updates.append(value)
        self.score += value


class MockQuestion:
    def __init__(self, score_value, scored=True, category_id=None):
        self.score_value = score_value
        self.scored = scored
        self.category_id = category_id

    def get_score_value(self):
        return self.score_value

    def is_scored(self, timer):
        return self.scored

    def get_category_id(self):
        return self.category_id


class MockSpinningWheel:
    def __init__(self):
        self.spin_called = False
        self.spin_count = 0

    def spin(self):
        self.spin_called = True
        self.spin_count += 1


class TestSession(unittest.TestCase):

    def setUp(self):
        self.player1 = MockPlayer("Alice", 100)
        self.player2 = MockPlayer("Bob", 300)
        self.player3 = MockPlayer("Charlie", 200)

        self.players = [self.player1, self.player2, self.player3]

        self.session = Session(fandom_id=1, players=self.players)

    def test_calculate_winner_returns_players_sorted_by_score_descending(self):
        ranking = self.session.calculate_winner()

        self.assertEqual(ranking[0], self.player2)
        self.assertEqual(ranking[1], self.player3)
        self.assertEqual(ranking[2], self.player1)

    def test_start_round_increments_round_counter(self):
        self.assertEqual(self.session.get_round_counter(), 0)

        self.session.start_round()

        self.assertEqual(self.session.get_round_counter(), 1)

    def test_start_round_resets_spin_counter_to_zero(self):
        self.session._Session__spinning_wheel = MockSpinningWheel()
        self.session.spin_wheel()
        self.session.spin_wheel()

        self.session.start_round()

        spin_counter = self.session._Session__spin_counter
        self.assertEqual(spin_counter, 0)

    def test_start_round_sets_state_to_waiting_for_spin(self):
        self.session.start_round()

        current_state = self.session._Session__current_state
        self.assertEqual(current_state, GameState.WAITING_FOR_SPIN)

    def test_can_spin_returns_true_when_spin_counter_is_less_than_or_equal_to_30(self):
        self.session._Session__spin_counter = 0
        self.assertTrue(self.session.can_spin())

        self.session._Session__spin_counter = 30
        self.assertTrue(self.session.can_spin())

    def test_can_spin_returns_false_when_spin_counter_is_greater_than_30(self):
        self.session._Session__spin_counter = 31

        self.assertFalse(self.session.can_spin())

    def test_spin_wheel_increments_spin_counter_when_can_spin(self):
        self.session._Session__spinning_wheel = MockSpinningWheel()
        self.session._Session__spin_counter = 0

        self.session.spin_wheel()

        self.assertEqual(self.session._Session__spin_counter, 1)

    def test_spin_wheel_calls_spinning_wheel_spin_when_can_spin(self):
        mock_wheel = MockSpinningWheel()
        self.session._Session__spinning_wheel = mock_wheel

        self.session.spin_wheel()

        self.assertTrue(mock_wheel.spin_called)
        self.assertEqual(mock_wheel.spin_count, 1)

    def test_spin_wheel_calls_spin_multiple_times(self):
        mock_wheel = MockSpinningWheel()
        self.session._Session__spinning_wheel = mock_wheel

        self.session.spin_wheel()
        self.session.spin_wheel()
        self.session.spin_wheel()

        self.assertTrue(mock_wheel.spin_called)
        self.assertEqual(mock_wheel.spin_count, 3)
        self.assertEqual(self.session._Session__spin_counter, 3)

    def test_spin_wheel_does_not_spin_when_cannot_spin(self):
        mock_wheel = MockSpinningWheel()
        self.session._Session__spinning_wheel = mock_wheel
        self.session._Session__spin_counter = 31

        self.session.spin_wheel()

        self.assertFalse(mock_wheel.spin_called)
        self.assertEqual(mock_wheel.spin_count, 0)
        self.assertEqual(self.session._Session__spin_counter, 31)

    def test_switch_player_moves_to_next_player(self):
        self.assertEqual(self.session._Session__active_player_index, 0)

        self.session.switch_player()

        self.assertEqual(self.session._Session__active_player_index, 1)

    def test_switch_player_wraps_back_to_first_player(self):
        self.session._Session__active_player_index = 2

        self.session.switch_player()

        self.assertEqual(self.session._Session__active_player_index, 0)

    def test_is_session_complete_returns_false_initially(self):
        self.assertFalse(self.session.is_session_complete())

    def test_is_session_complete_returns_true_when_round_counter_is_2_and_spin_counter_is_30(
        self,
    ):
        self.session._Session__round_counter = 2
        self.session._Session__spin_counter = 30

        self.assertTrue(self.session.is_session_complete())

    def test_is_session_complete_returns_false_when_round_counter_is_not_2(self):
        self.session._Session__round_counter = 1
        self.session._Session__spin_counter = 30

        self.assertFalse(self.session.is_session_complete())

    def test_is_session_complete_returns_false_when_spin_counter_is_not_30(self):
        self.session._Session__round_counter = 2
        self.session._Session__spin_counter = 29

        self.assertFalse(self.session.is_session_complete())

    def test_update_score_adds_question_value_when_question_is_scored(self):
        question = MockQuestion(score_value=500, scored=True)

        self.session.update_score(question)

        self.assertEqual(self.player1.get_score(), 600)
        self.assertEqual(self.player1.score_updates, [500])

    def test_update_score_subtracts_question_value_when_question_is_not_scored(self):
        question = MockQuestion(score_value=200, scored=False)

        self.session.update_score(question)

        self.assertEqual(self.player1.get_score(), -100)
        self.assertEqual(self.player1.score_updates, [-200])

    def test_update_score_updates_active_player_only(self):
        question = MockQuestion(score_value=100, scored=True)

        self.session.switch_player()
        self.session.update_score(question)

        self.assertEqual(self.player1.get_score(), 100)
        self.assertEqual(self.player2.get_score(), 400)
        self.assertEqual(self.player3.get_score(), 200)

    def test_set_and_get_active_question(self):
        question = MockQuestion(score_value=100, scored=True)

        self.session.set_active_question(question)

        self.assertIs(self.session.get_active_question(), question)


if __name__ == "__main__":
    unittest.main()
