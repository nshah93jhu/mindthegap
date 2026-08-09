import random
import re
from PyQt5.QtWidgets import QDialog
from PyQt5.QtCore import Qt, QTimer
from game_state import GameState
from main_window import Ui_Dialog
from prompt_redeem import Ui_PromptRedeem
from start_window import Ui_StartWindow
from session import Session
from database_manager import DatabaseManager
from player import Player
from sector_type import SectorType
from audio_controller import AudioPlayer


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
            ("start_game_dialog", "start_game_ui", Ui_StartWindow),
            ("prompt_redeem", "prompt_redeem_ui", Ui_PromptRedeem),
        ]

        for dialog_attr, ui_attr, ui_class in dialog_configs:
            dialog = QDialog()
            ui = ui_class()
            ui.setupUi(dialog)
            setattr(self, dialog_attr, dialog)
            setattr(self, ui_attr, ui)

        # make fandom buttons checkable
        self.start_game_ui.fandom_button_1.setCheckable(True)
        self.start_game_ui.fandom_button_2.setCheckable(True)
        self.start_game_ui.fandom_button_3.setCheckable(True)
        self.start_game_ui.fandom_button_4.setCheckable(True)
        self.start_game_ui.fandom_button_5.setCheckable(True)
        self.start_game_ui.fandom_button_6.setCheckable(True)

        # make game mode buttons checkable
        self.start_game_ui.single_player_button.setCheckable(True)
        self.start_game_ui.multi_player_button.setCheckable(True)

        # connect start button to start_game method
        self.start_game_ui.start_button.clicked.connect(lambda: self.start_game())

        # Connect Answer choice buttons to controller methods
        self.main_ui.choice1.clicked.connect(
            lambda: self.submit_answer(self.main_ui.choice1.text())
        )
        self.main_ui.choice2.clicked.connect(
            lambda: self.submit_answer(self.main_ui.choice2.text())
        )
        self.main_ui.choice3.clicked.connect(
            lambda: self.submit_answer(self.main_ui.choice3.text())
        )

        # connect spin button to start_game method
        self.main_ui.spin_button.clicked.connect(lambda: self.spin_wheel())

        # connect next turn button to next_turn method
        self.main_ui.next_turn.clicked.connect(lambda: self.next_turn())

        self.main_ui.next_round_button.clicked.connect(lambda: self.show_main_game())

        # QTimer that periodically refreshes the countdown label shown in the
        # question prompt dialog, based on the session's Timer instance
        self.countdown_timer = QTimer()
        self.countdown_timer.timeout.connect(self.update_countdown_display)

        # set up session
        self.session = None
        self._pending_sector = None

        # set up player mode
        self.single_mode = False

        # fire handle_spin_result only after the wheel animation finishes
        self.main_ui.wheel_widget.rotation_finished.connect(self._on_wheel_finished)

        # connect redeem submit button to redeem method
        self.prompt_redeem_ui.submit_button.clicked.connect(lambda: self.redeem_token())

        # connect play again button to reset_game method
        self.main_ui.play_again_button.clicked.connect(lambda: self.reset_game())

        # Create audio handler
        self.audio = AudioPlayer()
        self.main_ui.mute_sound_button.clicked.connect(self.audio.toggle_music)
        
        # Color scheme cycling: blue -> purple -> green -> blue ...
        self.color_scheme_order = ["blue", "purple", "green"]
        self.color_scheme_index = 0
        self.main_ui.color_scheme_button.clicked.connect(self.cycle_color_scheme)
        
    def show_start_window(self):
        self.populate_fandom_buttons()
        self.start_game_dialog.show()
        self.audio.main_audio()

    # This function starts the game
    def start_game(self):
        # check if the player information and play mode are valid, if not, raise ValueError
        try:
            self.instantiate_session()
        except ValueError as e:
            print(e)
            return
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
            if self.start_game_ui.single_player_button.isChecked():
                self.single_mode = True
                self.main_ui.wheel_widget.single_player = True
            else:
                self.start_game_ui.instruction_label.setStyleSheet("color: red;")
                self.start_game_ui.instruction_label.setText(
                    "Multi-player mode requires at least 2 player names to be input.")
                raise ValueError("Play mode and player information does not match.")

        else:
            if self.start_game_ui.single_player_button.isChecked():
                self.start_game_ui.instruction_label.setStyleSheet("color: red;")
                self.start_game_ui.instruction_label.setText(
                    "Single player mode requires that only 1 player name is input.")
                raise ValueError("Play mode and player information does not match.")

        # set fandom_id — check which fandom_button matches the selection
        fandom_id = 0
        for i, (fid, _) in enumerate(DatabaseManager.get_fandoms()):
            button = getattr(self.start_game_ui, f"fandom_button_{i + 1}")
            if button.isChecked():
                fandom_id = fid
                break

        self.session = Session(fandom_id, players=players)
        self.populate_data(fandom_id)

    # This function pull data from dataset and instantiates the session object with this data.
    def populate_data(self, fandom_id: int):
        self.db_manager = DatabaseManager(fandom_id=fandom_id)

        questions = self.db_manager.pull_question_list(fandom_id=fandom_id)
        self.session.populate_questions(questions)

        self.populate_categories_ui()
        self.update_question_button_scores(1)

        # Individual question category buttons connected to select_question method
        for score in [200, 400, 600, 800, 1000]:
            for category in range(1, 7):
                button = getattr(self.main_ui, f"c{category}_{score}_button")
                button.clicked.connect(
                    lambda checked, c=category, s=score: self.select_question(c, s)
                )

        # Category buttons connected to select_category, used for the Player's Choice
        # and Opponent's Choice wheel sectors where a category must be picked manually.
        for category in range(1, 7):
            category_button = getattr(self.main_ui, f"category{category}")
            category_button.clicked.connect(
                lambda checked, c=category: self.select_category(c)
            )

    def populate_categories_ui(self):
        game_board = self.session.get_active_game_board()
        category_names = game_board.get_category_names()

        for num in range(1, 7):
            button = getattr(self.main_ui, f"category{num}")
            button.setText(category_names[num - 1])

        # shuffle wheel, then sync spinning wheel sectors, then apply real names
        wheel = self.main_ui.wheel_widget
        wheel.shuffle_label_order()
        labels = wheel.SINGLE_SECTOR_LABELS if self.single_mode else wheel.MULTI_SECTOR_LABELS
        self.session.rebuild_wheel_sectors(labels)
        wheel.set_category_labels(category_names)

    def populate_fandom_buttons(self):
        fandoms = DatabaseManager.get_fandoms()  # static — no db_manager instance needed

        for i, (fandom_id, name) in enumerate(fandoms):
            button = getattr(self.start_game_ui, f"fandom_button_{i + 1}")
            button.setText(name)

    def update_question_button_scores(self, multiplier: int):
        for base_score in [200, 400, 600, 800, 1000]:
            for category in range(1, 7):
                button = getattr(self.main_ui, f"c{category}_{base_score}_button")
                button.setText(f"${base_score * multiplier}")

    # This function shows the main game window and hides the question prompt and answer result dialogs.
    def show_main_game(self):
        # handle round/game transition whenever spin 30 is reached,
        # regardless of which path (FREE_SPIN, BANKRUPT, redeem, etc.) got here
        if self.session.get_spin_counter() == 30:
            if self.session.get_round_counter() == 1:
                self.main_ui.stackedWidget.setCurrentIndex(3)
                self.session.start_round()
                self.populate_categories_ui()
                self.update_question_button_scores(2)
                return
            elif self.session.get_round_counter() == 2:
                self.main_ui.stackedWidget.setCurrentIndex(4)
                self.main_ui.winner_label.setWordWrap(True)
                self.main_ui.winner_label.resize(self.main_ui.winner_label.width(), 80)
                self.main_ui.winner_label.setText(self.print_winner())
                self.main_ui.ranking_label.setText(self.print_rankings())
                self.main_ui.player_rankings_text.setText("")
                self.main_ui.score_label_text.setText(
                    str(self.session.get_active_player().get_score())
                )
                self.audio.winner_audio()
                return

        self.main_ui.spin_counter_text.setText(str(self.session.get_spin_counter()))
        self.main_ui.round_label_text.setText(str(self.session.get_round_counter()))
        self.main_ui.player_label_text.setText(
            self.format_player_mainwindow_label(self.session.get_active_player())
        )
        self.main_ui.token_label_text.setText(
            self.format_token_label(self.session.get_active_player())
        )
        self.main_ui.score_label_text.setText(
            str(self.session.get_active_player().get_score())
        )

        # question/category selection is only valid right after a spin, so
        # clear out any buttons left enabled from the previous player's turn
        for q_button in self.main_ui.buttonGroup_questions.buttons():
            q_button.setEnabled(False)
        for cat_button in self.main_ui.buttonGroup_categories.buttons():
            cat_button.setEnabled(False)
        self.main_ui.spin_button.setEnabled(True)

        self.main_ui.spin_result_text.setText(
            "Waiting for " + self.session.get_active_player().get_name() + " to spin"
        )
        if not self.single_mode:
            self.main_ui.player_rankings_text.setText(self.print_rankings())
        self.main_game.show()
        self.main_ui.stackedWidget.setCurrentIndex(0)

    # This formats the player's name in the main window
    def format_player_mainwindow_label(self, player) -> str:
        return f"{player.get_name()}'s turn"

    # This formats the token label in the main window
    def format_token_label(self, player) -> str:
        return f"{player.get_token()}"
    
    # Cycles the top bar / category header color scheme each time the
    # color_scheme_button is clicked: blue -> purple -> green -> blue.
    def cycle_color_scheme(self):
        self.color_scheme_index = (
            self.color_scheme_index + 1
        ) % len(self.color_scheme_order)
        scheme = self.color_scheme_order[self.color_scheme_index]
        self.main_ui.apply_color_scheme(scheme)
        
    def spin_wheel(self):
        # if a spin result is still being resolved (e.g. waiting for a
        # category/question pick), ignore any extra clicks on the spin
        # button instead of wiping out the buttons that are currently enabled
        if not self.session.can_spin():
            return

        # disable all question and category buttons, and the spin button
        # itself, while the wheel is spinning
        for q_button in self.main_ui.buttonGroup_questions.buttons():
            q_button.setEnabled(False)
        for cat_button in self.main_ui.buttonGroup_categories.buttons():
            cat_button.setEnabled(False)
        self.main_ui.spin_button.setEnabled(False)

        wheel_spin_result = self.session.spin_wheel()
        self.main_ui.spin_counter_text.setText(str(self.session.get_spin_counter()))
        if wheel_spin_result is not None:
            self._pending_sector = wheel_spin_result
            self.spinning_wheel_anim(wheel_spin_result)
            print(wheel_spin_result)

    def _on_wheel_finished(self):
        if self._pending_sector is not None:
            self.handle_spin_result(self._pending_sector)
            self._pending_sector = None

    def spinning_wheel_anim(self, sector):
        self.audio.spin_audio()
        wheel = self.main_ui.wheel_widget
        # the pointer is fixed at the 12 o'clock position, which is 90 degrees
        # in Qt's drawPie convention (0 degrees = 3 o'clock, counter-clockwise)
        end = (90 - sector.start_degree) % 360
        start = (90 - sector.end_degree) % 360
        wheel.start_rotation(start, end, self.audio)
        print(sector.label)

    # This function reacts to the sector the wheel landed on: it updates the
    # session state and player score/tokens as needed, and highlights the
    # appropriate category/question buttons for the player to continue.
    def handle_spin_result(self, sector):
        # always refresh the player name and score labels after a spin
        self.main_ui.score_label_text.setText(
            str(self.session.get_active_player().get_score())
        )
        self.main_ui.player_label_text.setText(
            self.format_player_mainwindow_label(self.session.get_active_player())
        )

        if sector.sec_type == SectorType.CATEGORY:
            category_position = int(re.match(r"Category (\d+)", sector.label).group(1))
            game_board = self.session.get_active_game_board()
            selected_category = game_board.get_category_by_position(category_position)
            if selected_category and selected_category.get_unused_question():
                self.main_ui.spin_result_text.setText(
                    self.session.get_active_player().get_name()
                    + " got "
                    + selected_category.get_name()
                )
                self.session.set_state(GameState.WAITING_FOR_CATEGORY)
                self.highlight_selected_category(category_position)
            else:
                # every question in this category has been used already,
                # so let the same player spin again instead of getting stuck
                self.main_ui.spin_result_text.setText(
                    f"{sector.label} already complete - spin again!"
                )
                self.session.set_state(GameState.WAITING_FOR_SPIN)
                self.main_ui.spin_button.setEnabled(True)

        elif sector.sec_type == SectorType.FREE_SPIN:
            self.session.get_active_player().update_token(1)
            self.audio.gain_token()
            self.session.set_state(GameState.WAITING_FOR_SPIN)
            free_spin_message = (
                    self.session.get_active_player().get_name()
                    + " got Free Spin"
                    + " - spin again!"
            )
            if self.session.get_spin_counter() == 30:
                # keep the game board visible with the result message for a
                # moment before show_main_game() jumps to the round/end page
                self.main_ui.spin_result_text.setText(free_spin_message)
                QTimer.singleShot(3000, self.show_main_game)
            else:
                self.show_main_game()
                self.main_ui.spin_result_text.setText(free_spin_message)

        elif sector.sec_type == SectorType.LOSE_TURN:
            active_player = self.session.get_active_player()
            # on the last spin of the round/game, skip the redeem prompt
            # entirely (regardless of tokens) and go straight to the
            # round transition / end page
            if active_player.get_token() > 0 and self.session.get_spin_counter() != 30:
                # give the player a chance to redeem a token instead of losing their turn
                self.main_ui.spin_result_text.setText(
                    self.session.get_active_player().get_name()
                    + " got Lose Turn "
                    + " - redeem a token to spin again?"
                )
                self.session.set_state(GameState.TURN_ENDED)
                self.prompt_redeem_token()
            else:
                self.main_ui.spin_result_text.setText(
                    self.session.get_active_player().get_name()
                    + " got Lose Turn"
                    + " - no tokens to redeem, turn lost!"
                )
                # last spin of the round/game gets a longer pause so the
                # message is readable before the round/end page appears
                delay_ms = 3000 if self.session.get_spin_counter() == 30 else 4000
                QTimer.singleShot(delay_ms, self._switch_player_and_refresh)

        elif sector.sec_type == SectorType.BANKRUPT:
            self.session.get_active_player().declare_bankruptcy()
            self.main_ui.spin_result_text.setText(
                self.session.get_active_player().get_name()
                + " got "
                + sector.label
                + " - score reset to $0, turn lost!"
            )
            # last spin of the round/game gets a longer pause so the
            # message is readable before the round/end page appears
            delay_ms = 3000 if self.session.get_spin_counter() == 30 else 4000
            QTimer.singleShot(delay_ms, self._switch_player_and_refresh)

        elif sector.sec_type in (
                SectorType.PLAYERS_CHOICE,
                SectorType.OPPONENTS_CHOICE,
        ):
            game_board = self.session.get_active_game_board()
            if game_board.get_unused_question():
                if sector.sec_type == SectorType.PLAYERS_CHOICE:
                    self.main_ui.spin_result_text.setText(
                        self.session.get_active_player().get_name()
                        + " got Player's Choice "
                        + " - you can pick a category!"
                    )
                else:
                    self.main_ui.spin_result_text.setText(
                        self.session.get_active_player().get_name()
                        + " got Opponent's Choice "
                        + " - "
                        + self.session.get_next_player_name()
                        + " can pick a category!"
                    )
                self.session.set_state(GameState.WAITING_FOR_CATEGORY)
                self.highlight_category_choices()
            else:
                # every category has already been completed, so there is no
                # category left to choose from - let the same player spin
                # again instead of getting stuck with every button disabled
                self.main_ui.spin_result_text.setText(
                    f"{sector.label} - no categories left, spin again!"
                )
                self.session.set_state(GameState.WAITING_FOR_SPIN)
                self.main_ui.spin_button.setEnabled(True)

    # Passes the turn to the next player and refreshes the board; deferred via
    # QTimer.singleShot so the spin_result_text message stays visible briefly.
    def _switch_player_and_refresh(self):
        self.session.switch_player()
        self.session.set_state(GameState.WAITING_FOR_SPIN)
        self.show_main_game()

    # This function enables only the category buttons that still have unused
    # questions, letting a player pick a category (Player's/Opponent's Choice).
    def highlight_category_choices(self):
        game_board = self.session.get_active_game_board()

        for cat_button in self.main_ui.buttonGroup_categories.buttons():
            cat_num = int(re.match(r"category(\d+)", cat_button.objectName()).group(1))
            category = game_board.get_category_by_position(cat_num)
            cat_button.setEnabled(bool(category and category.get_unused_question()))

        for q_button in self.main_ui.buttonGroup_questions.buttons():
            q_button.setEnabled(False)

    # This function handles a manual category pick (Player's/Opponent's Choice),
    # highlighting the unused questions in the picked category.
    def select_category(self, category_position: int):
        if self.session.get_state() != GameState.WAITING_FOR_CATEGORY:
            return
        self.highlight_selected_category(category_position)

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

    # This function shows the question prompt dialog and hides the main game window.
    # updated: silvia
    def select_question(self, category_id, score):
        question = self.session.get_active_game_board().get_question(category_id, score)
        self.session.set_active_question(question)
        question.mark_used()
        self.session.get_timer().start_timer()
        self.update_countdown_display()
        self.countdown_timer.start(200)
        self.session.set_state(GameState.WAITING_FOR_ANSWER)
        self.main_ui.question.setWordWrap(True)
        self.main_ui.question.setAlignment(Qt.AlignCenter)
        self.main_ui.question.setText(question.get_question_text())

        # randomize the answers
        answers = [
            question.get_correct_answer_text(),
            question.get_incorrect_answer_1(),
            question.get_incorrect_answer_2(),
        ]

        random.shuffle(answers)

        self.main_ui.choice1.setText(answers[0])
        self.main_ui.choice2.setText(answers[1])
        self.main_ui.choice3.setText(answers[2])

        self.main_ui.stackedWidget.setCurrentIndex(1)

    # This function refreshes the question prompt dialog's timer label with
    # the number of seconds remaining on the current question's timer, and
    # stops the countdown once the timer has expired.
    def update_countdown_display(self):
        remaining_ms = self.session.get_timer().remain_time()
        remaining_sec = (remaining_ms + 999) // 1000
        self.main_ui.timer.setText(f"{remaining_sec}s")
        if remaining_ms <= 0:
            self.countdown_timer.stop()
            if self.session.get_state() == GameState.WAITING_FOR_ANSWER:
                self.submit_answer("")

    # this function selects an answer and check if it's correct. it updates player score and finish the turn.
    # If player answer wrong and has tokens, prompt to use a token
    # author: silvia
    def submit_answer(self, answer_text):
        timer = self.session.get_timer()
        question = self.session.get_active_question()
        active_player = self.session.get_active_player()

        question.set_response(answer_text)

        was_scored = question.is_scored(timer)

        correct_answer = question.get_correct_answer_text()

        timer.stop()
        self.countdown_timer.stop()

        self.session.update_score()

        value = str(question.get_score_value())

        correct_string = "Correct! + $" + value + "\n\n" + correct_answer + \
                         " was correct!"
        incorrect_string = "Incorrect! - $" + value + "\n\nThe correct answer was " \
                           + correct_answer + "!"

        if was_scored:
            self.main_ui.result.setText(correct_string)
            self.main_ui.result.setStyleSheet("background-color: rgb(50, 181, 100)")
            self.audio.correct_audio()
        else:
            self.main_ui.result.setText(incorrect_string)
            self.main_ui.result.setStyleSheet("background-color: rgb(220, 50, 50)")
            self.audio.incorrect_audio()

        self.main_ui.result.setWordWrap(True)
        self.main_ui.result.setAlignment(Qt.AlignCenter)

        self.main_ui.stackedWidget.setCurrentIndex(2)

        self.session.set_state(GameState.TURN_ENDED)
        # prompt player to redeem token
        if not was_scored and active_player.get_token() > 0:
            self.prompt_redeem_token()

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

    def redeem_token(self) -> bool:
        self.prompt_redeem.hide()

        player = self.session.get_active_player()

        if self.prompt_redeem_ui.yes_button.isChecked():
            if player.get_token() > 0:
                player.update_token(-1)
                self.audio.spend_token()

                self.session.set_state(GameState.WAITING_FOR_SPIN)
                self.show_main_game()

                return True

        if self.prompt_redeem_ui.no_button.isChecked():
            # Player does not redeem, so turn passes
            self.session.switch_player()
            self.session.set_state(GameState.WAITING_FOR_SPIN)
            self.show_main_game()
            return False

        return False

    # Same player continues (and may spin again) on a correct answer;
    # an incorrect answer passes the turn to the next player.
    def next_turn(self):
        if not self.session.get_last_answer_correct():
            self.session.switch_player()
        self.session.set_state(GameState.WAITING_FOR_SPIN)
        self.show_main_game()

    # this function prints the first place winner of the game
    # author: silvia
    def print_winner(self) -> str:
        result_string = ""
        if self.single_mode == True:
            result_string = self.session.get_active_player().get_name()
            if self.session.get_active_player().get_score() > 5000:
                return (
                        "Congratulations: "
                        + result_string
                        + " scores more than $5000 and you win!"
                )
            else:
                return (
                        "Sorry: " + result_string + " scores less than $5000 and you lose!"
                )
        else:
            result_list = self.session.calculate_winner()
            result_string = result_string + result_list[0].get_name()
            max_score = result_list[0].get_score()
            # deal with tie winners
            for i in range(1, len(result_list)):
                if result_list[i].get_score() == max_score:
                    result_string = result_string + " " + result_list[i].get_name()
            return "Congratulations: " + result_string + " wins!"

    # this function prints a list of rankings
    # author: silvia
    def print_rankings(self) -> str:
        ordinals = ["1st place", "2nd place", "3rd place", "4th place"]
        result_list = self.session.calculate_winner()
        result_string = "\n".join(
            f"{ordinals[i]}: {player.get_name()}, ${player.get_score():,}"
            if player.get_score() >= 0
            else f"{ordinals[i]}: {player.get_name()}, -${abs(player.get_score()):,}"
            for i, player in enumerate(result_list)
        )
        return result_string

    def reset_game(self):
        self.session = None
        self._pending_sector = None
        self.single_mode = False
        self.main_ui.wheel_widget.single_player = False
        self.start_game_ui.fandom_button_1.setChecked(False)
        self.start_game_ui.fandom_button_2.setChecked(False)
        self.start_game_ui.fandom_button_3.setChecked(False)
        self.start_game_ui.fandom_button_4.setChecked(False)
        self.start_game_ui.fandom_button_5.setChecked(False)
        self.start_game_ui.fandom_button_6.setChecked(False)
        self.start_game_ui.single_player_button.setChecked(False)
        self.start_game_ui.multi_player_button.setChecked(False)
        self.start_game_ui.player1_input.clear()
        self.start_game_ui.player2_input.clear()
        self.start_game_ui.player3_input.clear()
        self.start_game_ui.player4_input.clear()
        self.show_start_window()
