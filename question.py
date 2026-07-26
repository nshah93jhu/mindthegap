class Question:
    def __init__(
        self,
        question_id: int,
        question_text: str,
        correct_answer_text: str,
        incorrect_answer_1: str,
        incorrect_answer_2: str,
        base_score_value: int,
        multiplier: int,
        fandom_id: int,
        category_id: int,
        category_name: str = "",
    ):
        self.__question_id = question_id
        self.__question_text = question_text
        self.__correct_answer_text = correct_answer_text
        self.__incorrect_answer_1 = incorrect_answer_1
        self.__incorrect_answer_2 = incorrect_answer_2
        self.__base_score_value = base_score_value
        self.__multiplier = multiplier
        self.__fandom_id = fandom_id
        self.__category_id = category_id
        self.__category_name = category_name
        self.__used = False
        self.__response = None
        self.__scored = False

    def is_used(self) -> bool:
        return self.__used

    def mark_used(self):
        self.__used = True

    def get_score_value(self) -> int:
        return self.__base_score_value * self.__multiplier

    def get_correct_answer_text(self) -> str:
        return self.__correct_answer_text

    def set_response(self, response: str):
        self.__response = response

    def get_response(self) -> str:
        return self.__response

    def is_scored(self, timer) -> bool:
        if timer is None:
            return self.__scored
        else:
            return (
                self.__response == self.__correct_answer_text and not timer.is_expired()
            )

    def get_question_id(self) -> int:
        return self.__question_id

    def get_category_id(self) -> int:
        return self.__category_id

    def get_category_name(self) -> str:
        return self.__category_name

    def get_question_text(self) -> str:
        return self.__question_text

    def get_incorrect_answer_1(self) -> str:
        return self.__incorrect_answer_1

    def get_incorrect_answer_2(self) -> str:
        return self.__incorrect_answer_2
