import unittest
from player import Player


class MockQuestion:
    def __init__(self, value):
        self.value = value

    def get_value(self, round_id):
        return self.value * round_id


class MockResponse:
    def __init__(self, question_value, scored):
        self.question = MockQuestion(question_value)
        self.scored = scored

    def is_scored(self):
        return self.scored


class TestPlayer(unittest.TestCase):

    def test_player_initial_score_is_zero(self):
        player = Player("Alice")
        self.assertEqual(player.get_score(), 0)

    def test_player_initial_token_is_zero(self):
        player = Player("Alice")
        self.assertEqual(player.get_token(), 0)

    def test_update_score_correct_response(self):
        player = Player("Alice")
        response = MockResponse(question_value=100, scored=True)

        player.update_score(response, round_id=1)

        self.assertEqual(player.get_score(), 100)

    def test_update_score_incorrect_response(self):
        player = Player("Alice")
        response = MockResponse(question_value=100, scored=False)

        player.update_score(response, round_id=1)

        self.assertEqual(player.get_score(), -100)

    def test_update_score_multiple_times(self):
        player = Player("Alice")

        correct_response = MockResponse(question_value=200, scored=True)
        incorrect_response = MockResponse(question_value=50, scored=False)

        player.update_score(correct_response, round_id=1)
        player.update_score(incorrect_response, round_id=1)

        self.assertEqual(player.get_score(), 150)

    def test_update_token_positive_value(self):
        player = Player("Alice")

        player.update_token(1)

        self.assertEqual(player.get_token(), 1)

    def test_update_token_negative_value(self):
        player = Player("Alice")

        player.update_token(-1)
        player.update_token(-1)

        self.assertEqual(player.get_token(), -2)

    def test_declare_bankruptcy(self):
        player = Player("Alice")
        response = MockResponse(question_value=500, scored=True)

        player.update_score(response, round_id=2)
        self.assertEqual(player.get_score(), 1000)

        player.declare_bankruptcy()

        self.assertEqual(player.get_score(), 0)


if __name__ == "__main__":
    unittest.main()