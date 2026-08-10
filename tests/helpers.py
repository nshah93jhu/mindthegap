################################################################################################
# tests/helpers.py
#
# Purpose: shared test utilities for the integration suite - building a
# started Controller (multiplayer or single-player) without having to repeat
# the same start-screen setup in every test file.
#
# Author: Nishi Shah
# Date: 7/27/2026
################################################################################################
from controller import Controller

FANDOM_BUTTON_COUNT = 6


def startedController(qtbot, playerNames=("Alice", "Bob"), fandomButtonIndex=1,
                       singlePlayer=False):
    """
    Pre-conditions:  qtbot - the pytest-qt fixture
                     playerNames - tuple of 1-4 names (1 name only valid
                                   when singlePlayer=True)
                     fandomButtonIndex - 1-6, which fandom_button_N to check
                     singlePlayer - if True, checks single_player_button
                                    instead of multi_player_button
    Post-conditions: returns a Controller with a real Session/GameBoard
                      already populated from local_data.json and the main
                      game window showing.
    """
    controller = Controller.__new__(Controller)
    Controller.__init__(controller)
    qtbot.addWidget(controller.main_game)
    qtbot.addWidget(controller.start_game_dialog)
    qtbot.addWidget(controller.prompt_redeem)

    inputBoxes = [
        controller.start_game_ui.player1_input,
        controller.start_game_ui.player2_input,
        controller.start_game_ui.player3_input,
        controller.start_game_ui.player4_input,
    ]
    for inputBox, name in zip(inputBoxes, playerNames):
        inputBox.setText(name)

    fandomButton = getattr(controller.start_game_ui, f"fandom_button_{fandomButtonIndex}")
    fandomButton.setChecked(True)

    if singlePlayer:
        controller.start_game_ui.single_player_button.setChecked(True)
    else:
        controller.start_game_ui.multi_player_button.setChecked(True)

    controller.start_game()
    return controller
