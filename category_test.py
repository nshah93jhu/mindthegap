import unittest
from category import Category


class MockQuestion:
    def __init__(self, used=False):
        self.used = used
        self.mark_used_called = False

    def is_used(self):
        return self.used

    def mark_used(self):
        self.used = True
        self.mark_used_called = True


class TestCategory(unittest.TestCase):

    def test_is_category_complete_returns_true_when_all_questions_used(self):
        questions = [
            MockQuestion(used=True),
            MockQuestion(used=True),
            MockQuestion(used=True)
        ]

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=questions
        )

        self.assertTrue(category.is_category_complete())

    def test_is_category_complete_returns_false_when_some_questions_unused(self):
        questions = [
            MockQuestion(used=True),
            MockQuestion(used=False),
            MockQuestion(used=True)
        ]

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=questions
        )

        self.assertFalse(category.is_category_complete())

    def test_is_category_complete_returns_true_when_no_questions(self):
        questions = []

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=questions
        )

        self.assertTrue(category.is_category_complete())

    def test_mark_question_used_marks_given_question_as_used(self):
        question = MockQuestion(used=False)

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=[question]
        )

        category.mark_question_used(question)

        self.assertTrue(question.is_used())
        self.assertTrue(question.mark_used_called)

    def test_get_unused_question_returns_only_unused_questions(self):
        used_question = MockQuestion(used=True)
        unused_question_1 = MockQuestion(used=False)
        unused_question_2 = MockQuestion(used=False)

        questions = [
            used_question,
            unused_question_1,
            unused_question_2
        ]

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=questions
        )

        unused_questions = category.get_unused_question()

        self.assertEqual(len(unused_questions), 2)
        self.assertIn(unused_question_1, unused_questions)
        self.assertIn(unused_question_2, unused_questions)
        self.assertNotIn(used_question, unused_questions)

    def test_get_unused_question_returns_empty_list_when_all_questions_used(self):
        questions = [
            MockQuestion(used=True),
            MockQuestion(used=True)
        ]

        category = Category(
            category_id=1,
            fandom_id=10,
            name="Movies",
            questions=questions
        )

        unused_questions = category.get_unused_question()

        self.assertEqual(unused_questions, [])


if __name__ == "__main__":
    unittest.main()