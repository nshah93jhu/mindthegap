import unittest
from player import Player


class TestPlayer(unittest.TestCase):

    def setUp(self):
        self.player = Player("Alice")

    def test_player_initial_score_is_zero(self):
        self.assertEqual(self.player.get_score(), 0)

    def test_player_initial_token_is_zero(self):
        self.assertEqual(self.player.get_token(), 0)

    def test_get_name_returns_player_name(self):
        self.assertEqual(self.player.get_name(), "Alice")

    def test_update_score_positive_value(self):
        self.player.update_score(100)
        self.assertEqual(self.player.get_score(), 100)

    def test_update_score_negative_value(self):
        self.player.update_score(-50)
        self.assertEqual(self.player.get_score(), -50)

    def test_update_score_multiple_times(self):
        self.player.update_score(100)
        self.player.update_score(200)
        self.player.update_score(-50)

        self.assertEqual(self.player.get_score(), 250)

    def test_update_token_positive_value(self):
        self.player.update_token(3)
        self.assertEqual(self.player.get_token(), 3)

    def test_update_token_negative_value(self):
        self.player.update_token(5)
        self.player.update_token(-2)

        self.assertEqual(self.player.get_token(), 3)

    def test_update_token_multiple_times(self):
        self.player.update_token(1)
        self.player.update_token(2)
        self.player.update_token(3)

        self.assertEqual(self.player.get_token(), 6)

    def test_declare_bankruptcy_resets_score_to_zero(self):
        self.player.update_score(500)
        self.assertEqual(self.player.get_score(), 500)

        self.player.declare_bankruptcy()

        self.assertEqual(self.player.get_score(), 0)

    def test_declare_bankruptcy_does_not_reset_tokens(self):
        self.player.update_score(500)
        self.player.update_token(4)

        self.player.declare_bankruptcy()

        self.assertEqual(self.player.get_score(), 0)
        self.assertEqual(self.player.get_token(), 4)


if __name__ == "__main__":
    unittest.main()