from question import Question


class Category:
    def __init__(self, category_id: int):
        self.__category_id = category_id
        self.__fandom_id = None
        self.__name = None
        self.__questions = []

    def is_category_complete(self) -> bool:
        return all(question.is_used() for question in self.__questions)

    def mark_question_used(self, question: "Question"):
        question.mark_used()

    def get_unused_question(self) -> "list":
        result = []
        for question in self.__questions:
            if not question.is_used():
                result.append(question)
        return result

    def set_fandom_id(self, fandom_id: int):
        self.__fandom_id = fandom_id

    def set_name(self, name: str):
        self.__name = name

    def get_name(self) -> str:
        return self.__name

    # add a question to the category, checking for 3 errors
    def add_question(self, question: "Question"):
        if len(self.__questions) == 5:
            raise ValueError("Cannot add more than 5 questions to the category.")
        if question.get_category_id() != self.__category_id:
            raise ValueError("Question does not belong to this category.")
        if question.get_question_id() in [
            q.get_question_id() for q in self.__questions
        ]:
            raise ValueError("Question with this ID already exists in the category.")
        self.__questions.append(question)

    def get_category_id(self) -> int:
        return self.__category_id

    def get_question_by_score(self, score: int) -> "Question":
        for question in self.__questions:
            if question.get_base_score_value() == score:
                return question
        return None
