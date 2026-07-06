import random
import sys
import data_loading
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5.QtCore import Qt
from main_window import Ui_Dialog
from question_prompt import Ui_QuestionPromptDialog
from answer_result import Ui_AnswerResultDialog

# This class is responsible for managing the flow of the game.
class Controller:
    # This function initializes the Controller, creating the main game window,
    # question prompt dialog, and answer result dialog. It sets up the UI for
    # each dialog and connects the buttons to the appropriate methods for
    # showing and hiding the dialogs.
    def __init__(self):
        # Create actual dialog windows
        self.main_game = QDialog()
        self.question_prompt = QDialog()
        self.answer_result = QDialog()

        # Create UI objects
        self.main_ui = Ui_Dialog()
        self.question_ui = Ui_QuestionPromptDialog()
        self.answer_ui = Ui_AnswerResultDialog()

        # Set up UIs on the dialogs
        self.main_ui.setupUi(self.main_game)
        self.question_ui.setupUi(self.question_prompt)
        self.answer_ui.setupUi(self.answer_result)

        # Pull cateogories and questions from the database and update category buttons with the names
        self.question_list = data_loading.pull_question_list("Harry Potter")

        # Connect buttons directly to controller methods
        self.main_ui.spin_button.clicked.connect(self.show_random_category)

        # Individual question category buttons connected to show_question_prompt method
        self.main_ui.c1_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c2_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c3_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c4_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c5_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c6_200_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c1_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c2_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c3_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c4_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c5_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c6_400_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c1_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c2_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c3_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c4_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c5_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c6_600_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c1_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c2_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c3_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c4_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c5_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c6_800_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c1_1000_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c2_1000_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c3_1000_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c4_1000_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c5_1000_button.clicked.connect(self.show_question_prompt)
        self.main_ui.c6_1000_button.clicked.connect(self.show_question_prompt)

        self.question_ui.choice1.clicked.connect(self.show_answer_result)
        self.question_ui.choice2.clicked.connect(self.show_answer_result)
        self.question_ui.choice3.clicked.connect(self.show_answer_result)

        self.answer_ui.next_turn.clicked.connect(self.show_main_game)

    # This function shows the main game window and hides the question prompt and answer result dialogs.
    def show_main_game(self):
        self.answer_result.hide()
        self.question_prompt.hide()
        self.main_ui.spin_label.setText(f"")
        self.main_game.show()
    
    # This function shows the question prompt dialog and hides the main game window.
    def show_question_prompt(self):
        self.question_ui.question.setWordWrap(True)
        self.question_ui.question.setAlignment(Qt.AlignCenter)
        self.question_ui.question.setText(self.question_list[0][1])
        self.question_ui.choice1.setText(self.question_list[0][2])
        self.question_ui.choice2.setText(self.question_list[0][3])
        self.question_ui.choice3.setText(self.question_list[0][4])
        self.main_game.hide()
        self.question_prompt.show()
    
    # This function shows the answer result dialog and hides the question prompt dialog.
    def show_answer_result(self):
        self.question_prompt.hide()
        self.answer_ui.result.setText(f"Display if answer was Correct or Incorrect. Update score: +100 or -100")
        self.answer_ui.result.setWordWrap(True)
        self.answer_ui.result.setAlignment(Qt.AlignCenter)
        self.answer_result.show()

    # This function randomly selects a question category
    def show_random_category(self):
        wheel_sectors = ["Category 1", "Category 2", "Category 3", "Category 4", "Category 5", "Category 6"]
        category = random.choice(wheel_sectors)
        self.main_ui.spin_label.setText(f"{category}")
