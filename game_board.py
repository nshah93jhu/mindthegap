from category import Category
from question import Question


class GameBoard:
    def __init__(self):
        self.__active_category = None
        self.__categories = None

    def set_active_category(self, category: 'Category'):
        self.__active_category = category

    def get_active_category(self) -> 'Category':
        return self.__active_category

    def is_category_complete(self, category: 'Category') -> bool:
        return self.__active_category.is_category_complete()

    def initialize_categories(self, categories: list):
        self.__categories = categories

    def mark_question_used(self, question: 'Question'):
        question.mark_used()

    def get_unused_question(self) -> 'list':
        result = []
        for category in self.__categories:
            result.extend(category.get_unused_question())
        return result
    