import sys
from PyQt5.QtWidgets import QApplication, QDialog
from main_window import Ui_Dialog
from question_prompt import UiQuestionPromptDialog
from answer_result import UiAnswerResultDialog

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
        self.question_ui = UiQuestionPromptDialog()
        self.answer_ui = UiAnswerResultDialog()

        # Set up UIs on the dialogs
        self.main_ui.setup_Ui(self.main_game)
        self.question_ui.setup_Ui(self.question_prompt)
        self.answer_ui.setup_Ui(self.answer_result)

        # Connect buttons directly to controller methods
        # self.main_ui.pushButton.clicked.connect(self.show_question_prompt)

        self.question_ui.choice1.clicked.connect(self.show_answer_result)
        self.question_ui.choice2.clicked.connect(self.show_answer_result)
        self.question_ui.choice3.clicked.connect(self.show_answer_result)

        self.answer_ui.nextTurn.clicked.connect(self.show_main_game)

    # This function shows the main game window and hides the question prompt and answer result dialogs.
    def show_main_game(self):
        self.answer_result.hide()
        self.question_prompt.hide()
        self.main_game.show()
    
    # This function shows the question prompt dialog and hides the main game window.
    def show_question_prompt(self):
        self.main_game.hide()
        self.question_prompt.show()

    
    # This function shows the answer result dialog and hides the question prompt dialog.
    def show_answer_result(self):
        self.question_prompt.hide()
        self.answer_result.show()