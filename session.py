import random
from category import Category
from player import Player
from question import Question
from timer import Timer
from spinning_wheel import SpinningWheel
from game_board import GameBoard
from game_state import GameState
from itertools import groupby


class Session:
    def __init__(self, fandom_id, players):
        self.__fandom_id = fandom_id
        self.__players = players
        self.__player_count = len(players)
        self.__active_player_index = 0
        self.__spin_counter = 0
        self.__round_counter = 0
        self.__game_board1 = GameBoard()
        self.__game_board2 = GameBoard()
        self.__spinning_wheel = SpinningWheel()
        self.__current_state = GameState.WAITING_FOR_SPIN
        self.__timer = Timer()
        self.__active_question = None
        self.__last_answer_correct = False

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
        if (
            self.__current_state == GameState.WAITING_FOR_SPIN
            and self.__spin_counter <= 30
        ):
            return True
        else:
            return False

    def spin_wheel(self):
        if self.can_spin():
            self.__spin_counter += 1
            result = self.__spinning_wheel.spin()
            return result
        else:
            return None

    def is_session_complete(self) -> bool:
        return self.__round_counter == 2 and self.__spin_counter == 30

    # making 2 full game boards, each with 6 categories and 5 questions per category
    def populate_questions(self, questions: list) -> list:
        self.__game_board1 = GameBoard()
        self.__game_board2 = GameBoard()

        category_map = {}
        for category_id, group in groupby(questions, key=lambda q: q["category_id"]):
            cat_questions = list(group)
            category_map[category_id] = (
                cat_questions[0]["category_name"],
                cat_questions,
            )

        # Randomly select 12 unique categories and split evenly between rounds
        selected = random.sample(list(category_map.items()), k=12)
        round_cats = {1: selected[:6], 2: selected[6:]}

        # Build categories and questions for both game boards
        question_id = 1
        for round_num, game_board in [
            (1, self.__game_board1),
            (2, self.__game_board2),
        ]:
            for category_id, (name, cat_questions) in round_cats[round_num]:
                category = Category(category_id)
                category.set_name(name)
                category.set_fandom_id(self.__fandom_id)
                # Each of the 5 money buttons (200/400/600/800/1000) needs
                # exactly one question. Picking by score value here (instead
                # of blindly taking the first 5 rows) guarantees this even
                # though the incoming row order isn't guaranteed - the source
                # data has 3 questions per score tier per category, and a
                # naive positional slice could grab duplicate tiers and skip
                # others, leaving some money buttons permanently unmatched
                # (and greyed out) even though the category still has an
                # unused question sitting behind a different tier.
                for target_score in (200, 400, 600, 800, 1000):
                    q = next(
                        (
                            cq
                            for cq in cat_questions
                            if cq["score_value"] == target_score
                        ),
                        None,
                    )
                    if q is None:
                        continue
                    question = Question(
                        question_id=question_id,
                        question_text=q["question_text"],
                        correct_answer_text=q["answer_text"],
                        incorrect_answer_1=q["incorrect_answer_1"],
                        incorrect_answer_2=q["incorrect_answer_2"],
                        base_score_value=q["score_value"],
                        multiplier=round_num,
                        fandom_id=self.__fandom_id,
                        category_id=category_id,
                        category_name=name,
                    )
                    category.add_question(question)
                    question_id += 1
                game_board.add_category(category)

    def update_score(self, question=None):
        active_player = self.__players[self.__active_player_index]
        if question is None:
            question = self.__active_question
            scored = question.get_scored()
        else:
            scored = question.is_scored(self.__timer)
        value = question.get_score_value()
        if scored:
            active_player.update_score(value)
            self.__last_answer_correct = True
        else:
            active_player.update_score(-value)
            self.__last_answer_correct = False

    def get_last_answer_correct(self) -> bool:
        return self.__last_answer_correct

    def get_round_counter(self) -> int:
        return self.__round_counter

    def get_fandom_id(self) -> int:
        return self.__fandom_id

    def get_fandom_name(self) -> int:
        if self.get_fandom_id() == 1:
            return "Harry Potter"
        else:
            return "Star Wars"

    def get_spin_counter(self) -> int:
        return self.__spin_counter

    def get_active_game_board(self) -> GameBoard:
        if self.__round_counter <= 1:
            return self.__game_board1
        return self.__game_board2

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

    def get_player_count(self) -> int:
        return self.__player_count

    def get_next_player_name(self) -> str:
        next_index = (self.__active_player_index + 1) % self.__player_count
        return self.__players[next_index].get_name()
