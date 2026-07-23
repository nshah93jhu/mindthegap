import unittest
from question import Question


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