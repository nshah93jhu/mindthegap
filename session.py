from category import Category
from question import Question
from timer import Timer
from spinning_wheel import SpinningWheel
from game_board import GameBoard
from game_state import GameState


class Session:
    def __init__(self, fandom_id, players):
        self.__fandom_id = fandom_id
        self.__players = players
        self.__player_count = len(players)
        self.__active_player_index = 0
        self.__spin_counter = 0
        self.__round_counter = 0
        self.__spinning_wheel = SpinningWheel()
        self.__game_board1 = GameBoard()
        self.__game_board2 = GameBoard()
        self.__current_state = GameState.WAITING_FOR_SPIN
        self.__timer = Timer()

    def calculate_winner(self) -> "list":
        ranking = []
        ranking = sorted(
            self.__players, key=lambda player: player.get_score(), reverse=True
        )
        return ranking

    def switch_player(self):
        self.__active_player_index = (
            self.__active_player_index + 1
        ) % self.__player_count

    def start_round(self):
        self.__round_counter += 1
        self.__spin_counter = 0
        self.__current_state = GameState.WAITING_FOR_SPIN

    def can_spin(self) -> bool:
        return self.__spin_counter <= 30

    def spin_wheel(self):
        if self.can_spin():
            self.__spin_counter += 1
            self.__spinning_wheel.spin()

    def is_session_complete(self) -> bool:
        return self.__round_counter == 2 and self.__spin_counter == 30

    # making 2 full game boards, each with 6 categories and 5 questions per category
    def populate_questions(
        self, questions1: list, questions2: list, categories_ids: list, fandom_id: int
    ):
        for id in categories_ids:
            category1 = Category(id)
            category2 = Category(id)
            category1.set_fandom_id(fandom_id)
            category2.set_fandom_id(fandom_id)
            for question in questions1:
                if question.get_category_id() == id:
                    category1.add_question(question)
            for question in questions2:
                if question.get_category_id() == id:
                    category2.add_question(question)
            self.__game_board1.add_category(category1)
            self.__game_board2.add_category(category2)

    def update_score(self, question: "Question"):
        active_player = self.__players[self.__active_player_index]
        value = question.get_score_value()
        if question.is_scored(self.__timer):
            active_player.update_score(value)
        else:
            active_player.update_score(-value)

    def get_round_counter(self) -> int:
        return self.__round_counter
