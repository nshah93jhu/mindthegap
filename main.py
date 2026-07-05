import sys
from PyQt5.QtWidgets import QApplication
from controller import Controller
# This is the main entry point for the application. It initializes 
# the QApplication, creates a Controller instance to manage the game
# state, and shows the main game window. The application runs until 
# the user exits, at which point it cleans up and exits gracefully.
def main():
    app = QApplication(sys.argv)
    
    # Initialize the controller to hold everything in memory
    controller = Controller()
    controller.main_game.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
