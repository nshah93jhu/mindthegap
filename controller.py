import random
import re

from PyQt5.QtWidgets import QDialog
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


# This class is responsible for managing the flow of the game.
class Controller:
    # This function initializes the Controller, creating the main game window,
    # question prompt dialog, and answer result dialog. It sets up the UI for
    # each dialog and connects the buttons to the appropriate methods for
    # showing and hiding the dialogs.
    def __init__(self):
        # Create actual dialog windows
        dialog_configs = [
            ("main_game", "main_ui", Ui_Dialog),
            ("question_prompt", "question_ui", Ui_QuestionPromptDialog),
            ("answer_result", "answer_ui", Ui_AnswerResultDialog),
            ("start_game_dialog", "start_game_ui", Ui_StartWindow),
            ("end_game", "end_game_ui", Ui_EndWindow),
            ("prompt_redeem", "prompt_redeem_ui", Ui_PromptRedeem),
        ]

        for dialog_attr, ui_attr, ui_class in dialog_configs:
            dialog = QDialog()
            ui = ui_class()
            ui.setupUi(dialog)
            setattr(self, dialog_attr, dialog)
            setattr(self, ui_attr, ui)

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

        # connect spin button to start_game method
        self.main_ui.spin_button.clicked.connect(lambda: self.spin_wheel())

        self.answer_ui.next_turn.clicked.connect(self.next_turn)

        # set up session
        self.session = None

        # connect redeem submit button to redeem method
        self.prompt_redeem_ui.submit_button.clicked.connect(lambda: self.redeem_token())

    # This function shows the main game window and hides the question prompt and answer result dialogs.
    def show_main_game(self):
        self.answer_result.hide()
        self.question_prompt.hide()
        self.main_ui.player_label_text.setText(
            self.session.get_active_player().get_name()
        )
        self.main_ui.score_label_text.setText(
            str(self.session.get_active_player().get_score())
        )
        self.main_game.show()

    def populate_categories_ui(self):
        # fill board before the session starts while round counter is still 0
        category_names = []
        game_board = self.session.get_active_game_board()
        category_names = game_board.get_category_names()

        for num in range(1, 7):
            button = getattr(self.main_ui, f"category{num}")
            button.setText(category_names[num - 1])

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

        # randomize the answers
        answers = [
            question.get_correct_answer_text(),
            question.get_incorrect_answer_1(),
            question.get_incorrect_answer_2(),
        ]

        random.shuffle(answers)

        self.question_ui.choice1.setText(answers[0])
        self.question_ui.choice2.setText(answers[1])
        self.question_ui.choice3.setText(answers[2])

        active_player = self.session.get_active_player()
        self.question_ui.player_info.setText(
            "Player: "
            + active_player.get_name()
            + " in Category: "
            + str(question.get_category_name())
        )
        self.question_ui.score_and_round.setText(
            f"Score: {active_player.get_score()}     Token available: {active_player.get_token()}  Round {self.session.get_round_counter()}"
        )
        self.main_game.hide()
        self.question_prompt.show()

    def next_turn(self):
        if not self.session.get_last_answer_correct():
            self.session.switch_player()
            self.session.set_state(GameState.TURN_ENDED)
        self.main_ui.player_label_text.setText(
            self.session.get_active_player().get_name()
        )
        self.show_main_game()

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

    # This function starts the game
    def start_game(self):
        self.instantiate_session()
        self.session.start_round()
        self.show_main_game()
        self.start_game_dialog.hide()

    # This function defines players and instantiates session using Player information. Also makes
    # call to grab the data from JSON file.
    def instantiate_session(self):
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
        fandom_id = 0
        if self.start_game_ui.harry_potter_button.isChecked():
            fandom_id = 1
        elif self.start_game_ui.star_wars_button.isChecked():
            fandom_id = 2

        self.session = Session(fandom_id, players=players)
        self.populate_data(fandom_id)

    # This function pull data from dataset and instantiates the session object with this data.
    def populate_data(self, fandom_id: int):
        self.db_manager = DatabaseManager(fandom_id=fandom_id)

        questions = self.db_manager.pull_question_list(fandom_id=fandom_id)
        self.session.populate_questions(questions)

        self.populate_categories_ui()

        # Individual question category buttons connected to show_question_prompt method
        for score in [200, 400, 600, 800, 1000]:
            for category in range(1, 7):
                button = getattr(self.main_ui, f"c{category}_{score}_button")
                button.clicked.connect(
                    lambda checked, c=category, s=score: self.select_question(c, s)
                )

    def spin_wheel(self):
        wheel_spin_result = self.session.spin_wheel()
        if wheel_spin_result is not None:
            self.spinning_wheel_anim(wheel_spin_result)
            self.session.set_state(GameState.WAITING_FOR_CATEGORY)
            print(wheel_spin_result)

    def spinning_wheel_anim(self, sector):
        wheel = self.main_ui.wheel_widget
        end = (360 - sector.start_degree + 100) % 360
        start = (360 - sector.end_degree + 100) % 360
        wheel.start_rotation(start, end)
        print(sector.label)
        self.session.start_round()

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
            f"Score: {active_player.get_score()} Round {self.session.get_round_counter()}"
        )
        self.answer_result.show()
        self.session.set_state(GameState.TURN_ENDED)
        self.session.complete_turn()
        if self.session.is_round_transition_pending() is False and self.session.get_round_counter() == 2:
            self.populate_categories_ui() 

    # this function selects an answer and check if it's correct. it updates player score and finish the turn.
    # If player answer wrong and has tokens, prompt to use a token
    # author: silvia
    def submit_answer(self, answer_text):
        timer = self.session.get_timer()
        question = self.session.get_active_question()
        active_player = self.session.get_active_player()

        question.set_response(answer_text)

        was_scored = question.is_scored(timer)

        timer.stop()

        self.session.update_score()

        value = str(question.get_score_value())

        correct_string = active_player.get_name() + "\n" + "Correct! +$" + value
        incorrect_string = active_player.get_name() + "\n" + "Incorrect! -$" + value

        if was_scored:
            self.answer_ui.result.setText(correct_string)
        else:
            self.answer_ui.result.setText(incorrect_string)

        self.answer_ui.result.setWordWrap(True)
        self.answer_ui.result.setAlignment(Qt.AlignCenter)

        self.answer_ui.score_and_round.setText(
            f"Score: {active_player.get_score()}    Token available: {active_player.get_token()}  in Round {self.session.get_round_counter()}"
        )

        self.question_prompt.hide()
        self.answer_result.show()

        self.session.set_state(GameState.TURN_ENDED)
        # prompt player to redeem token
        if not was_scored and active_player.get_token() > 0:
            self.prompt_redeem_token()

    def show_start_window(self):
        self.start_game_dialog.show()

    def highlight_selected_category(self, category_position: int):
        game_board = self.session.get_active_game_board()
        selected_category = game_board.get_category_by_position(category_position)
        unused_ids = set()
        if selected_category:
            unused_ids = {
                q.get_question_id() for q in selected_category.get_unused_question()
            }

        for cat_button in self.main_ui.buttonGroup_categories.buttons():
            cat_num = int(re.match(r"category(\d+)", cat_button.objectName()).group(1))
            cat_button.setEnabled(cat_num == category_position)

        for q_button in self.main_ui.buttonGroup_questions.buttons():
            match = re.match(r"c(\d+)_(\d+)_button", q_button.objectName())
            cat_num, score = int(match.group(1)), int(match.group(2))
            if cat_num != category_position:
                q_button.setEnabled(False)
                continue
            question = (
                selected_category.get_question_by_score(score)
                if selected_category
                else None
            )
            q_button.setEnabled(
                question is not None and question.get_question_id() in unused_ids
            )

    def redeem_token(self) -> bool:
        self.prompt_redeem.hide()

        player = self.session.get_active_player()

        if self.prompt_redeem_ui.yes_button.isChecked():
            if player.get_token() > 0:
                player.update_token(-1)

                self.session.set_state(GameState.WAITING_FOR_SPIN)

                self.answer_result.hide()
                self.question_prompt.hide()
                self.main_game.show()

                return True

        if self.prompt_redeem_ui.no_button.isChecked():
            # Player does not redeem, so turn passes
            self.session.switch_player()
            self.session.set_state(GameState.WAITING_FOR_SPIN)

            self.answer_result.hide()
            self.question_prompt.hide()
            self.main_game.show()
            return False

        return False

    def prompt_redeem_token(self):
        active_player = self.session.get_active_player()

        self.prompt_redeem_ui.prompt_redeem_label.setText(
            active_player.get_name()
            + " has "
            + str(active_player.get_token())
            + " token(s). Redeem one to spin again?"
        )

        self.prompt_redeem_ui.yes_button.setChecked(False)
        self.prompt_redeem_ui.no_button.setChecked(False)

        self.prompt_redeem.show()
