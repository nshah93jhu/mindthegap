import random
import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5.QtCore import Qt
from end_window import Ui_EndWindow
from game_state import GameState
from main_window import Ui_Dialog
from prompt_redeem import Ui_PromptRedeem
from question_prompt import Ui_QuestionPromptDialog
from answer_result import Ui_AnswerResultDialog
from start_window import Ui_StartWindow
from session import Session
from database_manager import DatabaseManager
from player import Player

from database_manager import DatabaseManager
from game_board import GameBoard
from category import Category
import question
from session import Session
from player import Player
from timer import Timer


# This class is responsible for managing the flow of the game.
class Controller:
    # This function initializes the Controller, creating the main game window,
    # question prompt dialog, and answer result dialog. It sets up the UI for
    # each dialog and connects the buttons to the appropriate methods for
    # showing and hiding the dialogs.
    def __init__(self):
        # Setup Class Connections
        self.db_manager = DatabaseManager(fandom_id=1)
        self.db_manager.connect_database()
        self.fandom = "Harry Potter"

        self.game_board = GameBoard()

        # Create actual dialog windows
        # TODO: these 3 parts of code can merge using for loop
        self.main_game = QDialog()
        self.question_prompt = QDialog()
        self.answer_result = QDialog()
        self.start_game_dialog = QDialog()
        self.end_game = QDialog()
        self.prompt_redeem = QDialog()

        # Create UI objects
        self.main_ui = Ui_Dialog()
        self.question_ui = Ui_QuestionPromptDialog()
        self.answer_ui = Ui_AnswerResultDialog()
        self.start_game_ui = Ui_StartWindow()
        self.end_game_ui = Ui_EndWindow()
        self.prompt_redeem_ui = Ui_PromptRedeem()

        # Set up UIs on the dialogs
        self.main_ui.setupUi(self.main_game)
        self.question_ui.setupUi(self.question_prompt)
        self.answer_ui.setupUi(self.answer_result)
        self.start_game_ui.setupUi(self.start_game_dialog)
        self.end_game_ui.setupUi(self.end_game)
        self.prompt_redeem_ui.setupUi(self.prompt_redeem)

        # Connect buttons directly to controller methods
        self.main_ui.spin_button.clicked.connect(self.show_random_category)

        # connect start button to start_game method
        self.start_game_ui.start_button.clicked.connect(lambda: self.start_game())

        # Connect Answer choice buttons to controller methods
        self.question_ui.choice1.clicked.connect(
            lambda: self.submit_answer(self.question_ui.choice1.text())
        )
        self.question_ui.choice2.clicked.connect(
            lambda: self.submit_answer(self.question_ui.choice2.text())
        )
        self.question_ui.choice3.clicked.connect(
            lambda: self.submit_answer(self.question_ui.choice3.text())
        )

        self.answer_ui.next_turn.clicked.connect(self.show_main_game)

        # set up session
        self.session = None

        # connect redeem submit button to redeem method
        self.prompt_redeem_ui.submit_button.clicked.connect(lambda: self.redeem_token())

    # This function shows the main game window and hides the question prompt and answer result dialogs.
    def show_main_game(self):
        self.answer_result.hide()
        self.question_prompt.hide()
        self.main_game.show()

    def populate_categories_ui(self, categories):
        for num in range(1, 7):
            button = getattr(self.main_ui, f"category{num}")
            button.setText(categories[num - 1][1])

    # This function shows the question prompt dialog and hides the main game window.
    # updated: silvia
    def select_question(self, category_id, score):
        question = self.session.get_active_game_board().get_question(category_id, score)
        self.session.set_active_question(question)
        question.mark_used()
        self.session.get_timer().start_timer()
        self.session.set_state(GameState.WAITING_FOR_ANSWER)
        self.question_ui.question.setWordWrap(True)
        self.question_ui.question.setAlignment(Qt.AlignCenter)
        self.question_ui.question.setText(question.get_question_text())
        self.question_ui.choice1.setText(question.get_correct_answer_text())
        self.question_ui.choice2.setText(question.get_incorrect_answer_1())
        self.question_ui.choice3.setText(question.get_incorrect_answer_2())
        active_player = self.session.get_active_player()
        self.question_ui.player_info.setText(
            "Player: "
            + active_player.get_name()
            + " in Category: "
            + str(question.get_category_id())
        )
        self.question_ui.score_and_round.setText(
            f"Score: {active_player.get_score()}     Token available: {active_player.get_token()}  Round {self.session.get_round_counter()}"
        )
        self.main_game.hide()
        self.question_prompt.show()

    # This function randomly selects a question category
    def show_random_category(self):
        wheel_sectors = [
            "Category 1",
            "Category 2",
            "Category 3",
            "Category 4",
            "Category 5",
            "Category 6",
        ]
        category = random.choice(wheel_sectors)

    # this function prints the first place winner of the game
    # author: silvia
    def print_winner(self) -> str:
        result_string = ""
        result_list = self.session.calculate_winner()
        result_string = result_string + result_list[0].get_name()
        max_score = result_list[0].get_score()
        # deal with tie winners
        for i in range(1, len(result_list)):
            if result_list[i].get_score() == max_score:
                result_string = result_string + " " + result_list[i].get_name()
        return result_string

    # this function prints a list of rankings
    # author: silvia
    def print_rankings(self) -> str:
        result_list = self.session.calculate_winner()
        result_string = "\n".join(
            player.get_name() + ": " + str(player.get_score()) for player in result_list
        )
        return result_string

    # This function shows the end game dialog and hides the answer result dialog.
    # author: silvia
    def show_end_game(self):
        self.answer_result.hide()
        self.end_game_ui.winner_label.setText(self.print_winner())
        self.end_game_ui.ranking_label.setText(self.print_rankings())
        self.end_game.show()

    def start_game(self):
        players = []
        if self.start_game_ui.player1_input.text() != "":
            player1 = Player(self.start_game_ui.player1_input.text())
            players.append(player1)
        if self.start_game_ui.player2_input.text() != "":
            player2 = Player(self.start_game_ui.player2_input.text())
            players.append(player2)
        if self.start_game_ui.player3_input.text() != "":
            player3 = Player(self.start_game_ui.player3_input.text())
            players.append(player3)
        if self.start_game_ui.player4_input.text() != "":
            player4 = Player(self.start_game_ui.player4_input.text())
            players.append(player4)

        if len(players) < 2:
            raise ValueError("Game must have at least 2 player to start.")

        # set fandom_id
        # if self.start_game_ui.harry_potter_button.isChecked():
        #     fandom_id = 1
        # if self.start_game_ui.star_wars_button.isChecked():
        #     fandom_id = 2

        self.session = Session(fandom_id=1, players=players)
        self.db_manager.connect_database()

        # Pull categories and questions from the database and update category buttons with the names
        if self.db_manager.connection_status:
            categories1 = self.db_manager.get_categories()
            self.session.populate_questions(
                self.db_manager, categories=categories1, fandom_id=1, round=1
            )

            categories2 = self.db_manager.get_categories()
            self.session.populate_questions(
                self.db_manager, categories=categories2, fandom_id=1, round=2
            )

            self.db_manager.disconnect_database()
            self.populate_categories_ui(categories1)
        else:
            local_questions = self.db_manager.pull_local_question_list(
                target_fandom="Harry Potter"
            )
            self.session.populate_questions_local(local_questions, fandom_id=1)
            local_categories = [
                (cat_id, name)
                for cat_id, name in enumerate(
                    dict.fromkeys(q[0] for q in local_questions), start=1
                )
            ]
            self.populate_categories_ui(local_categories)

        # Individual question category buttons connected to show_question_prompt method
        for score in [200, 400, 600, 800, 1000]:
            for category in range(1, 7):
                button = getattr(self.main_ui, f"c{category}_{score}_button")
                button.clicked.connect(
                    lambda checked, c=category, s=score: self.select_question(c, s)
                )
        self.session.start_round()

        self.show_main_game()
        self.start_game_dialog.hide()

    # this function selects an answer and check if it's correct. it updates player score and finish the turn
    # author: silvia
    def submit_answer(self, answer_text):
        timer = self.session.get_timer()
        timer.stop()
        question = self.session.get_active_question()
        active_player = self.session.get_active_player()
        # store player response
        question.set_response(answer_text)
        self.session.update_score()
        value = str(question.get_score_value())
        correct_string = active_player.get_name() + "\n" + "Correct! +$" + value
        incorrect_string = active_player.get_name() + "\n" + "Incorrect! -$" + value
        if question.is_scored(timer):
            self.answer_ui.result.setText(correct_string)
        else:
            self.answer_ui.result.setText(incorrect_string)
        self.answer_ui.result.setWordWrap(True)
        self.answer_ui.result.setAlignment(Qt.AlignCenter)
        self.answer_ui.score_and_round.setText(
            f"Score: {active_player.get_score()}    Token available: {active_player.get_token()}  in Round {self.session.get_round_counter()}"
        )
        self.answer_result.show()
        self.session.set_state(GameState.TURN_ENDED)

    def show_start_window(self):
        self.start_game_dialog.show()
