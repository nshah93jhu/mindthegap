# class PlayerResponse:
#     def __init__(self, player: 'Player', question: 'Question', player_response: str, timer: 'Timer'):
#         self.__player = player
#         self.__question = question
#         self.__player_response = player_response
#         self.__timer = timer

#     def is_scored(self)-> bool:
#         return (self.__question.get_correct_answer_text() == self.__player_response
#                 and not self.__timer.is_expired())