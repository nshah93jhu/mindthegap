import unittest
from question import Question


class MockTimer:
    def __init__(self, expired=False):
        self.expired = expired

    def is_expired(self):
        return self.expired


class TestQuestion(unittest.TestCase):

    def setUp(self):
        self.question = Question(
            question_id=1,
            question_text="What is the capital of France?",
            correct_answer_text="Paris",
            incorrect_answer_1="London",
            incorrect_answer_2="Berlin",
            base_score_value=100,
            multiplier=2,
            fandom_id=10,
            category_id=5
        )

    def test_question_initially_not_used(self):
        self.assertFalse(self.question.is_used())

    def test_mark_used_sets_question_to_used(self):
        self.question.mark_used()
        self.assertTrue(self.question.is_used())

    def test_get_score_value_returns_base_score_times_multiplier(self):
        self.assertEqual(self.question.get_score_value(), 200)

    def test_get_correct_answer_text_returns_correct_answer(self):
        self.assertEqual(self.question.get_correct_answer_text(), "Paris")

    def test_initial_response_is_none(self):
        self.assertIsNone(self.question.get_response())

    def test_set_response_stores_response(self):
        self.question.set_response("Paris")
        self.assertEqual(self.question.get_response(), "Paris")

    def test_set_response_can_change_existing_response(self):
        self.question.set_response("London")
        self.assertEqual(self.question.get_response(), "London")

        self.question.set_response("Paris")
        self.assertEqual(self.question.get_response(), "Paris")

    def test_is_scored_without_timer_initially_false(self):
        self.assertFalse(self.question.is_scored())

    def test_is_scored_with_timer_returns_true_when_response_correct_and_timer_not_expired(self):
        timer = MockTimer(expired=False)

        self.question.set_response("Paris")

        self.assertTrue(self.question.is_scored(timer))

    def test_is_scored_with_timer_returns_false_when_response_correct_but_timer_expired(self):
        timer = MockTimer(expired=True)

        self.question.set_response("Paris")

        self.assertFalse(self.question.is_scored(timer))

    def test_is_scored_with_timer_returns_false_when_response_incorrect_and_timer_not_expired(self):
        timer = MockTimer(expired=False)

        self.question.set_response("London")

        self.assertFalse(self.question.is_scored(timer))

    def test_is_scored_with_timer_returns_false_when_response_incorrect_and_timer_expired(self):
        timer = MockTimer(expired=True)

        self.question.set_response("London")

        self.assertFalse(self.question.is_scored(timer))

    def test_is_scored_with_timer_returns_false_when_no_response_set(self):
        timer = MockTimer(expired=False)

        self.assertFalse(self.question.is_scored(timer))

    def test_get_question_id_returns_question_id(self):
        self.assertEqual(self.question.get_question_id(), 1)

    def test_get_category_id_returns_category_id(self):
        self.assertEqual(self.question.get_category_id(), 5)

    def test_get_score_value_with_multiplier_one(self):
        question = Question(
            question_id=2,
            question_text="Question text",
            correct_answer_text="Answer",
            incorrect_answer_1="Wrong 1",
            incorrect_answer_2="Wrong 2",
            base_score_value=300,
            multiplier=1,
            fandom_id=10,
            category_id=5
        )

        self.assertEqual(question.get_score_value(), 300)

    def test_get_score_value_with_zero_multiplier(self):
        question = Question(
            question_id=3,
            question_text="Question text",
            correct_answer_text="Answer",
            incorrect_answer_1="Wrong 1",
            incorrect_answer_2="Wrong 2",
            base_score_value=300,
            multiplier=0,
            fandom_id=10,
            category_id=5
        )

        self.assertEqual(question.get_score_value(), 0)


if __name__ == "__main__":
    unittest.main()