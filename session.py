from category import Category
from player import Player
from question import Question
from timer import Timer
from spinning_wheel import SpinningWheel
from game_board import GameBoard
from game_state import GameState


class Session:
    def __init__(self, parent, fandom_id, players):
        self.parent = parent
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
        self.__active_question = None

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
        if self.__current_state == GameState.WAITING_FOR_SPIN and self.__spin_counter <= 30:
            return True
        else:
            return False

    def spin_wheel(self):
        if self.can_spin():
            self.__spin_counter += 1
            result = self.__spinning_wheel.get_spin_result()
            return result
        else:
            return None

    def is_session_complete(self) -> bool:
        return self.__round_counter == 2 and self.__spin_counter == 30

    # making 2 full game boards, each with 6 categories and 5 questions per category
    def populate_questions(
        self, db_manager, categories: list, fandom_id: int, round: int
    ):
        for c in categories:
            question_list = db_manager.pull_question_list(c[0])
            category = Category(c[0])
            category.set_name(c[1])
            category.set_fandom_id(fandom_id)
            for q in question_list:
                question = Question(
                    question_id=q[0],
                    question_text=q[1],
                    correct_answer_text=q[2],
                    incorrect_answer_1=q[3],
                    incorrect_answer_2=q[4],
                    base_score_value=q[5],
                    multiplier=round,
                    fandom_id=1,
                    category_id=c[0],
                )
                category.add_question(question)
            if round == 1:
                self.__game_board1.add_category(category)
            elif round == 2:
                self.__game_board2.add_category(category)

    def update_score(self):
        active_player = self.__players[self.__active_player_index]
        value = self.__active_question.get_score_value()
        if self.__active_question.is_scored(self.__timer):
            active_player.update_score(value)
        else:
            active_player.update_score(-value)

    def get_round_counter(self) -> int:
        return self.__round_counter

    def get_active_game_board(self) -> GameBoard:
        if self.__round_counter <= 1:
            return self.__game_board1
        return self.__game_board2

    def populate_questions_local(self, questions: list, fandom_id: int):
        self.__game_board1 = GameBoard()
        self.__game_board2 = GameBoard()

        # Group questions by category name, preserving insertion order
        category_map = {}
        for q in questions:
            name = q[0]
            if name not in category_map:
                category_map[name] = []
            category_map[name].append(q)

        # Build categories and questions for both game boards
        question_id = 1
        for category_id, (name, cat_questions) in enumerate(
            category_map.items(), start=1
        ):
            for round_num, game_board in [
                (1, self.__game_board1),
                (2, self.__game_board2),
            ]:
                category = Category(category_id)
                category.set_name(name)
                category.set_fandom_id(fandom_id)
                for q in cat_questions:
                    question = Question(
                        question_id=question_id,
                        question_text=q[1],
                        correct_answer_text=q[2],
                        incorrect_answer_1=q[3],
                        incorrect_answer_2=q[4],
                        base_score_value=q[5],
                        multiplier=round_num,
                        fandom_id=fandom_id,
                        category_id=category_id,
                    )
                    category.add_question(question)
                    question_id += 1
                game_board.add_category(category)

    def set_state(self, game_state: GameState):
        self.__current_state = game_state

    def get_state(self):
        return self.__current_state

    def set_active_question(self, question):
        self.__active_question = question

    def get_active_question(self) -> Question:
        return self.__active_question

    def get_timer(self):
        return self.__timer

    def get_active_player(self) -> Player:
        return self.__players[self.__active_player_index]

    def increment_round_counter(self):
        self.__round_counter += 1
