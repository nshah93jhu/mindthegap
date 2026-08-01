from category import Category
from question import Question


class GameBoard:
    def __init__(self):
        self.__active_category = None
        self.__categories = []

    def set_active_category(self, category: 'Category'):
        self.__active_category = category

    def get_active_category(self) -> 'Category':
        return self.__active_category

    def is_category_complete(self, category: 'Category') -> bool:
        return self.__active_category.is_category_complete()

    # add a category to the game board, checking for 2 errors
    def add_category(self, category: Category):
        if len(self.__categories) == 6:
            raise ValueError("Cannot add more than 6 categories to the game board.")
        if category.get_category_id() in [cat.get_category_id() for cat in self.__categories]:
            raise ValueError("Category with this ID already exists on the game board.")
        self.__categories.append(category)

    def mark_question_used(self, question: 'Question'):
        question.mark_used()

    def get_unused_question(self) -> 'list':
        result = []
        for category in self.__categories:
            result.extend(category.get_unused_question())
        return result

    def get_category_names(self) -> list:
        return [cat.get_name() for cat in self.__categories]

    def get_question(self, col: int, score: int) -> 'Question':
        category = self.__categories[col - 1]
        return category.get_question_by_score(score)
    
    def get_category_by_position(self, position: int) -> 'Category':
        #1-indexed position matching category1..category6 / c{n}_{score} buttons
        if 1 <= position <= len(self.__categories):
            return self.__categories[position - 1]
        return None
        