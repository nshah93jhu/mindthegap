import unittest
from database_manager import DatabaseManager


class TestDatabaseManager(unittest.TestCase):

    def setUp(self):
        self.db_hp = DatabaseManager(fandom_id=1)
        self.db_sw = DatabaseManager(fandom_id=2)

    # --- _load_local_data ---

    def test_load_local_data_returns_dataframe_with_expected_columns(self):
        expected = {"question_id", "category_id", "question_text", "answer_text",
                    "incorrect_answer_1", "incorrect_answer_2", "score_value",
                    "fandom_id", "category_name"}
        self.assertEqual(set(self.db_hp.local_df.columns), expected)

    def test_load_local_data_returns_360_total_rows(self):
        self.assertEqual(len(self.db_hp.local_df), 360)

    # --- pull_question_list ---

    def test_pull_question_list_returns_list(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        self.assertIsInstance(result, list)

    def test_pull_question_list_returns_dicts(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        self.assertIsInstance(result[0], dict)

    def test_pull_question_list_harry_potter_returns_180_questions(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        self.assertEqual(len(result), 180)

    def test_pull_question_list_star_wars_returns_180_questions(self):
        result = self.db_sw.pull_question_list(fandom_id=2)
        self.assertEqual(len(result), 180)

    def test_pull_question_list_only_returns_requested_fandom(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        fandom_ids = {q["fandom_id"] for q in result}
        self.assertEqual(fandom_ids, {1})

    def test_pull_question_list_returns_12_unique_categories(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        category_ids = {q["category_id"] for q in result}
        self.assertEqual(len(category_ids), 12)

    def test_pull_question_list_each_category_has_15_questions(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        counts = {}
        for q in result:
            counts[q["category_id"]] = counts.get(q["category_id"], 0) + 1
        for cat_id, count in counts.items():
            self.assertEqual(count, 15, f"Category {cat_id} has {count} questions, expected 15")

    def test_pull_question_list_results_sorted_by_category_id(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        category_ids = [q["category_id"] for q in result]
        self.assertEqual(category_ids, sorted(category_ids))

    def test_pull_question_list_dict_has_required_keys(self):
        result = self.db_hp.pull_question_list(fandom_id=1)
        required_keys = {"question_id", "category_id", "category_name", "fandom_id",
                         "question_text", "answer_text", "incorrect_answer_1",
                         "incorrect_answer_2", "score_value"}
        self.assertTrue(required_keys.issubset(result[0].keys()))

    def test_pull_question_list_unknown_fandom_returns_empty(self):
        result = self.db_hp.pull_question_list(fandom_id=99)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()

