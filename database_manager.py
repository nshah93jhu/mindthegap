################################################################################################
# This program contains methods for getting questions from the database.
# Date: 7/4/2026
################################################################################################
import pandas as pd
import json
import os
import sys


def _resource_path(relative_path: str) -> str:
    """Return the absolute path to a resource, works for dev and PyInstaller."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


class DatabaseManager:
    def __init__(self, fandom_id: int):
        self.used_question_id = []
        self.fandom_id = fandom_id
        self.local_df = self._load_local_data()

    def _load_local_data(self) -> pd.DataFrame:
        """Load local_data.json once and return a merged DataFrame.
        Columns: question_id, category_id, question_text, answer_text,
                 incorrect_answer_1, incorrect_answer_2, score_value,
                 category_name, fandom_id
        """
        json_path = _resource_path("local_data.json")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        questions_df = pd.DataFrame(data["questions"])
        categories_df = pd.DataFrame(data["categories"]).rename(
            columns={"name": "category_name"}
        )
        return questions_df.merge(categories_df, on="category_id")

    def pull_question_list(self, fandom_id: int):
        df = self.local_df[self.local_df["fandom_id"] == fandom_id].sort_values("category_id")
        return df.to_dict("records")

    @staticmethod
    def get_fandoms() -> list:
        """Return [(fandom_id, fandom_name), ...] from local_data.json."""
        json_path = _resource_path("local_data.json")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [(entry["fandom_id"], entry["fandom"]) for entry in data["fandoms"]]