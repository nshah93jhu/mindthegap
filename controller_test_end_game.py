import unittest
from unittest.mock import Mock


class MockPlayer:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def get_name(self):
        return self.name

    def get_score(self):
        return self.score


class MockSession:
    def __init__(self, players):
        self.players = players

    def calculate_winner(self):
        return self.players


class TestEndGameMethods(unittest.TestCase):

    def setUp(self):
        """
        We create a fake object that has the same attributes needed by:
        print_winner()
        print_rankings()
        show_end_game()
        """

        class TestableGameUI:
            def print_winner(self) -> str:
                result_string = ""
                result_list = self.session.calculate_winner()

                result_string = result_string + result_list[0].get_name()
                max_score = result_list[0].get_score()

                for i in range(1, len(result_list)):
                    if result_list[i].get_score() == max_score:
                        result_string = result_string + " " + result_list[i].get_name()

                return result_string

            def print_rankings(self) -> str:
                result_list = self.session.calculate_winner()

                result_string = "\n".join(
                    player.get_name() + ": " + str(player.get_score())
                    for player in result_list
                )

                return result_string

            def show_end_game(self):
                self.answer_result.hide()
                self.end_game_ui.winner_label.setText(self.print_winner())
                self.end_game_ui.ranking_label.setText(self.print_rankings())
                self.end_game.show()

        self.ui = TestableGameUI()

    def test_print_winner_returns_single_winner_name(self):
        players = [
            MockPlayer("Alice", 300),
            MockPlayer("Bob", 200),
            MockPlayer("Charlie", 100),
        ]

        self.ui.session = MockSession(players)

        result = self.ui.print_winner()

        self.assertEqual(result, "Alice")

    def test_print_winner_returns_multiple_names_when_tied(self):
        players = [
            MockPlayer("Alice", 300),
            MockPlayer("Bob", 300),
            MockPlayer("Charlie", 100),
        ]

        self.ui.session = MockSession(players)

        result = self.ui.print_winner()

        self.assertEqual(result, "Alice Bob")

    def test_print_winner_ignores_players_with_lower_scores(self):
        players = [
            MockPlayer("Alice", 500),
            MockPlayer("Bob", 500),
            MockPlayer("Charlie", 300),
            MockPlayer("David", 100),
        ]

        self.ui.session = MockSession(players)

        result = self.ui.print_winner()

        self.assertEqual(result, "Alice Bob")

    def test_print_rankings_returns_players_with_scores(self):
        players = [
            MockPlayer("Alice", 300),
            MockPlayer("Bob", 200),
            MockPlayer("Charlie", 100),
        ]

        self.ui.session = MockSession(players)

        result = self.ui.print_rankings()

        expected = "Alice: 300\nBob: 200\nCharlie: 100"

        self.assertEqual(result, expected)

    def test_show_end_game_hides_answer_result_sets_labels_and_shows_end_game(self):
        players = [
            MockPlayer("Alice", 300),
            MockPlayer("Bob", 200),
            MockPlayer("Charlie", 100),
        ]

        self.ui.session = MockSession(players)

        self.ui.answer_result = Mock()
        self.ui.end_game = Mock()

        self.ui.end_game_ui = Mock()
        self.ui.end_game_ui.winner_label = Mock()
        self.ui.end_game_ui.ranking_label = Mock()

        self.ui.show_end_game()

        self.ui.answer_result.hide.assert_called_once()
        self.ui.end_game.show.assert_called_once()

        self.ui.end_game_ui.winner_label.setText.assert_called_once_with("Alice")
        self.ui.end_game_ui.ranking_label.setText.assert_called_once_with(
            "Alice: 300\nBob: 200\nCharlie: 100"
        )


if __name__ == "__main__":
    unittest.main()
