from question import Question

class Category:
    def __init__(self, category_id: int, fandom_id: int, name: str, questions: list):
        self.__category_id = category_id
        self.__fandom_id = fandom_id
        self.__name = name
        self.__questions = questions

    def is_category_complete(self) -> bool:
        return all(question.is_used() for question in self.__questions)

    def mark_question_used(self, question: 'Question'):
        question.mark_used()

    def get_unused_question(self) -> 'list':
        result = []
        for question in self.__questions:
            if not question.is_used():
               result.append(question)
        return result 
        