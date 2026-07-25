import unittest
from player_response import PlayerResponse


class MockQuestion:
    def __init__(self, correct_answer_text):
        self.correct_answer_text = correct_answer_text
    def get_correct_answer_text(self):
        return self.correct_answer_text

class MockTimer:
    def __init__(self, expired):
        self.expired = expired

    def is_expired(self):
        return self.expired


class MockPlayer:
    pass


class TestPlayerResponse(unittest.TestCase):

    def test_is_scored_correct_answer_timer_not_expired(self):
        player = MockPlayer()
        question = MockQuestion(correct_answer_text="Paris")
        timer = MockTimer(expired=False)

        response = PlayerResponse(
            player=player,
            question=question,
            player_response="Paris",
            timer=timer
        )

        self.assertTrue(response.is_scored())

    def test_is_scored_correct_answer_timer_expired(self):
        player = MockPlayer()
        question = MockQuestion(correct_answer_text="Paris")
        timer = MockTimer(expired=True)

        response = PlayerResponse(
            player=player,
            question=question,
            player_response="Paris",
            timer=timer
        )

        self.assertFalse(response.is_scored())

    def test_is_scored_incorrect_answer_timer_not_expired(self):
        player = MockPlayer()
        question = MockQuestion(correct_answer_text="Paris")
        timer = MockTimer(expired=False)

        response = PlayerResponse(
            player=player,
            question=question,
            player_response="London",
            timer=timer
        )

        self.assertFalse(response.is_scored())

    def test_is_scored_incorrect_answer_timer_expired(self):
        player = MockPlayer()
        question = MockQuestion(correct_answer_text="Paris")
        timer = MockTimer(expired=True)

        response = PlayerResponse(
            player=player,
            question=question,
            player_response="London",
            timer=timer
        )

        self.assertFalse(response.is_scored())


if __name__ == "__main__":
    unittest.main()