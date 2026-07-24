import unittest
from game_board import GameBoard


class MockQuestion:
    def __init__(self, used=False):
        self.used = used
        self.mark_used_called = False

    def is_used(self):
        return self.used

    def mark_used(self):
        self.used = True
        self.mark_used_called = True


class MockCategory:
    def __init__(self, category_id, complete=False, unused_questions=None):
        self.category_id = category_id
        self.complete = complete
        self.unused_questions = unused_questions if unused_questions is not None else []

    def get_category_id(self):
        return self.category_id

    def is_category_complete(self):
        return self.complete

    def get_unused_question(self):
        return self.unused_questions


class TestGameBoard(unittest.TestCase):

    def setUp(self):
        self.game_board = GameBoard()

    def test_initial_active_category_is_none(self):
        self.assertIsNone(self.game_board.get_active_category())

    def test_set_active_category(self):
        category = MockCategory(category_id=1)

        self.game_board.set_active_category(category)

        self.assertIs(self.game_board.get_active_category(), category)

    def test_is_category_complete_returns_true_for_active_complete_category(self):
        category = MockCategory(category_id=1, complete=True)

        self.game_board.set_active_category(category)

        self.assertTrue(self.game_board.is_category_complete(category))

    def test_is_category_complete_returns_false_for_active_incomplete_category(self):
        category = MockCategory(category_id=1, complete=False)

        self.game_board.set_active_category(category)

        self.assertFalse(self.game_board.is_category_complete(category))

    def test_add_category_successfully(self):
        category = MockCategory(category_id=1)

        self.game_board.add_category(category)

        self.assertEqual(self.game_board.get_unused_question(), [])

    def test_add_category_raises_error_when_more_than_six_categories(self):
        for i in range(6):
            self.game_board.add_category(MockCategory(category_id=i))

        with self.assertRaises(ValueError) as context:
            self.game_board.add_category(MockCategory(category_id=7))

        self.assertEqual(
            str(context.exception),
            "Cannot add more than 6 categories to the game board."
        )

    def test_add_category_raises_error_when_duplicate_category_id(self):
        category_1 = MockCategory(category_id=1)
        category_2 = MockCategory(category_id=1)

        self.game_board.add_category(category_1)

        with self.assertRaises(ValueError) as context:
            self.game_board.add_category(category_2)

        self.assertEqual(
            str(context.exception),
            "Category with this ID already exists on the game board."
        )

    def test_mark_question_used_marks_question_as_used(self):
        question = MockQuestion(used=False)

        self.game_board.mark_question_used(question)

        self.assertTrue(question.is_used())
        self.assertTrue(question.mark_used_called)

    def test_get_unused_question_returns_unused_questions_from_all_categories(self):
        question_1 = MockQuestion(used=False)
        question_2 = MockQuestion(used=False)
        question_3 = MockQuestion(used=False)

        category_1 = MockCategory(
            category_id=1,
            unused_questions=[question_1, question_2]
        )
        category_2 = MockCategory(
            category_id=2,
            unused_questions=[question_3]
        )

        self.game_board.add_category(category_1)
        self.game_board.add_category(category_2)

        unused_questions = self.game_board.get_unused_question()

        self.assertEqual(len(unused_questions), 3)
        self.assertIn(question_1, unused_questions)
        self.assertIn(question_2, unused_questions)
        self.assertIn(question_3, unused_questions)

    def test_get_unused_question_returns_empty_list_when_no_categories(self):
        self.assertEqual(self.game_board.get_unused_question(), [])

    def test_get_unused_question_returns_empty_list_when_categories_have_no_unused_questions(self):
        category_1 = MockCategory(category_id=1, unused_questions=[])
        category_2 = MockCategory(category_id=2, unused_questions=[])

        self.game_board.add_category(category_1)
        self.game_board.add_category(category_2)

        self.assertEqual(self.game_board.get_unused_question(), [])


if __name__ == "__main__":
    unittest.main()
    