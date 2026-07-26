import random
import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5.QtCore import Qt
from main_window import Ui_Dialog
from question_prompt import Ui_QuestionPromptDialog
from answer_result import Ui_AnswerResultDialog
from database_manager import DatabaseManager
from game_board import GameBoard
from category import Category
from question import Question
from session import Session
from player import Player 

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

        # Connect buttons directly to controller methods
        self.main_ui.spin_button.clicked.connect(self.show_random_category)



        self.question_ui.choice1.clicked.connect(self.show_answer_result)
        self.question_ui.choice2.clicked.connect(self.show_answer_result)
        self.question_ui.choice3.clicked.connect(self.show_answer_result)

        self.answer_ui.next_turn.clicked.connect(self.show_main_game)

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
    def show_question_prompt(self, category_id, score):
        question = self.session.get_active_game_board().get_question(category_id, score)

        self.question_ui.question.setWordWrap(True)
        self.question_ui.question.setAlignment(Qt.AlignCenter)
        self.question_ui.question.setText(question.get_question_text())
        self.question_ui.choice1.setText(question.get_correct_answer_text())
        self.question_ui.choice2.setText(question.get_incorrect_answer_1())
        self.question_ui.choice3.setText(question.get_incorrect_answer_2())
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

    def start_game(self):
        players = []
        player1 = Player("Emily")         
        players.append(player1)              

        self.session = Session(fandom_id=1, players=players)
       
        # Pull categories and questions from the database and update category buttons with the names
        categories1 = self.db_manager.get_categories()
        self.session.populate_questions(self.db_manager, categories=categories1, fandom_id=1, round=1)

        categories2 = self.db_manager.get_categories()
        self.session.populate_questions(self.db_manager, categories=categories2, fandom_id=1, round=2)
        
        self.db_manager.disconnect_database()
        self.populate_categories_ui(categories1)

        # Individual question category buttons connected to show_question_prompt method
        for score in [200, 400, 600, 800, 1000]:
            for category in range(1, 7):
                button = getattr(self.main_ui, f"c{category}_{score}_button")
                button.clicked.connect(lambda checked, c=category, s=score: self.show_question_prompt(c, s))

        self.show_main_game()
       
        
