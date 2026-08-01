import unittest
from category import Category


class MockQuestion:
    def __init__(self, question_id, category_id, used=False):
        self.question_id = question_id
        self.category_id = category_id
        self.used = used
        self.mark_used_called = False

    def is_used(self):
        return self.used

    def mark_used(self):
        self.used = True
        self.mark_used_called = True

    def get_category_id(self):
        return self.category_id

    def get_question_id(self):
        return self.question_id


class TestCategory(unittest.TestCase):

    def setUp(self):
        self.category = Category(category_id=1)

    def test_get_category_id(self):
        self.assertEqual(self.category.get_category_id(), 1)

    def test_new_category_is_complete_when_no_questions(self):
        self.assertTrue(self.category.is_category_complete())

    def test_add_question_successfully(self):
        question = MockQuestion(question_id=101, category_id=1)

        self.category.add_question(question)

        unused_questions = self.category.get_unused_question()
        self.assertEqual(len(unused_questions), 1)
        self.assertIn(question, unused_questions)

    def test_add_question_wrong_category_id_raises_value_error(self):
        question = MockQuestion(question_id=101, category_id=2)

        with self.assertRaises(ValueError) as context:
            self.category.add_question(question)

        self.assertEqual(
            str(context.exception),
            "Question does not belong to this category."
        )

    def test_add_duplicate_question_id_raises_value_error(self):
        question1 = MockQuestion(question_id=101, category_id=1)
        question2 = MockQuestion(question_id=101, category_id=1)

        self.category.add_question(question1)

        with self.assertRaises(ValueError) as context:
            self.category.add_question(question2)

        self.assertEqual(
            str(context.exception),
            "Question with this ID already exists in the category."
        )

    def test_add_more_than_five_questions_raises_value_error(self):
        for i in range(5):
            question = MockQuestion(question_id=i, category_id=1)
            self.category.add_question(question)

        extra_question = MockQuestion(question_id=999, category_id=1)

        with self.assertRaises(ValueError) as context:
            self.category.add_question(extra_question)

        self.assertEqual(
            str(context.exception),
            "Cannot add more than 5 questions to the category."
        )

    def test_get_unused_question_returns_only_unused_questions(self):
        used_question = MockQuestion(question_id=101, category_id=1, used=True)
        unused_question_1 = MockQuestion(question_id=102, category_id=1, used=False)
        unused_question_2 = MockQuestion(question_id=103, category_id=1, used=False)

        self.category.add_question(used_question)
        self.category.add_question(unused_question_1)
        self.category.add_question(unused_question_2)

        unused_questions = self.category.get_unused_question()

        self.assertEqual(len(unused_questions), 2)
        self.assertIn(unused_question_1, unused_questions)
        self.assertIn(unused_question_2, unused_questions)
        self.assertNotIn(used_question, unused_questions)

    def test_get_unused_question_returns_empty_list_when_all_questions_used(self):
        question1 = MockQuestion(question_id=101, category_id=1, used=True)
        question2 = MockQuestion(question_id=102, category_id=1, used=True)

        self.category.add_question(question1)
        self.category.add_question(question2)

        unused_questions = self.category.get_unused_question()

        self.assertEqual(unused_questions, [])

    def test_is_category_complete_returns_false_when_any_question_unused(self):
        question1 = MockQuestion(question_id=101, category_id=1, used=True)
        question2 = MockQuestion(question_id=102, category_id=1, used=False)

        self.category.add_question(question1)
        self.category.add_question(question2)

        self.assertFalse(self.category.is_category_complete())

    def test_is_category_complete_returns_true_when_all_questions_used(self):
        question1 = MockQuestion(question_id=101, category_id=1, used=True)
        question2 = MockQuestion(question_id=102, category_id=1, used=True)

        self.category.add_question(question1)
        self.category.add_question(question2)

        self.assertTrue(self.category.is_category_complete())

    def test_mark_question_used(self):
        question = MockQuestion(question_id=101, category_id=1, used=False)

        self.category.add_question(question)
        self.category.mark_question_used(question)

        self.assertTrue(question.is_used())
        self.assertTrue(question.mark_used_called)

    def test_set_fandom_id_does_not_raise_error(self):
        self.category.set_fandom_id(10)

    def test_set_name_does_not_raise_error(self):
        self.category.set_name("Movies")


if __name__ == "__main__":
    unittest.main()