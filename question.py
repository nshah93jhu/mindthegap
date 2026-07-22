class Question:
    def __init__(self, question_id, question_text, correct_answer_text, incorrect_answer_1, 
                 incorrect_answer_2, base_score_value, multiplier, fandom_id, category_id):
        self.__question_id = question_id
        self.__question_text = question_text
        self.__correct_answer_text = correct_answer_text
        self.__incorrect_answer_1 = incorrect_answer_1
        self.__incorrect_answer_2 = incorrect_answer_2
        self.__base_score_value = base_score_value
        self.__multiplier = multiplier
        self.__fandom_id = fandom_id
        self.__category_id = category_id
        self.__used = False