################################################################################################
# Unit tests for controller.py
#
# Purpose: These tests validate the SKELETAL ARCHITECTURE of Trivia Wheelhouse -
# specifically that the three subsystems (Main Game window, Question Prompt
# window, and Answer Result window) are correctly wired together by the
# Controller and pass messages to one another as described in the SRS. This
# matches the Skeletal Increment rubric requirement to demonstrate "working
# architecture" and "messaging...between subsystems."
#
# These tests use pytest-qt (the qtbot fixture) to simulate real button clicks,
# the same way a player would interact with the game, instead of calling the
# button-handler methods directly.
################################################################################################
import pytest
from PyQt5.QtCore import Qt
from controller import Controller


@pytest.fixture
def controller(qtbot):
    """
    Pre-conditions: none.
    Post-conditions: returns a fully wired-up Controller instance, with its
    three dialog windows registered with qtbot so Qt can process signals
    during the test.
    """
    ctrl = Controller()
    qtbot.addWidget(ctrl.main_game)
    qtbot.addWidget(ctrl.question_prompt)
    qtbot.addWidget(ctrl.answer_result)
    return ctrl


def test_spin_button_displays_a_valid_category(qtbot, controller):
    """
    Clicking Spin (frontend) should trigger the backend's random category
    selection and message the result back to the spin_label (frontend).
    """
    valid_categories = [
        "Category 1", "Category 2", "Category 3",
        "Category 4", "Category 5", "Category 6",
    ]

    qtbot.mouseClick(controller.main_ui.spin_button, Qt.LeftButton)

    assert controller.main_ui.spin_label.text() in valid_categories


def test_category_button_opens_question_prompt_with_data(qtbot, controller):
    """
    Clicking a category/money button (frontend) should hide the main game
    window, show the Question Prompt window, and populate it with question
    text and choices pulled from the backend's question_list. This is the
    core "messaging between subsystems" the rubric asks for.
    """
    qtbot.mouseClick(controller.main_ui.c1_200_button, Qt.LeftButton)

    assert controller.main_game.isHidden()
    assert controller.question_prompt.isVisible()

    expected_question = controller.question_list[0][1]
    expected_choice1 = controller.question_list[0][2]
    assert controller.question_ui.question.text() == expected_question
    assert controller.question_ui.choice1.text() == expected_choice1


def test_answer_choice_opens_answer_result(qtbot, controller):
    """
    Clicking an answer choice (frontend) should hide the Question Prompt
    window and show the Answer Result window with a result message
    (backend logic communicated back to the frontend).
    """
    qtbot.mouseClick(controller.main_ui.c1_200_button, Qt.LeftButton)
    qtbot.mouseClick(controller.question_ui.choice1, Qt.LeftButton)

    assert controller.question_prompt.isHidden()
    assert controller.answer_result.isVisible()
    assert controller.answer_ui.result.text() != ""


def test_next_turn_returns_to_main_game_and_resets_label(qtbot, controller):
    """
    Clicking Next Turn (frontend) on the Answer Result window should close
    out that window and the Question Prompt window, return to the Main Game
    window, and reset the spin_label so the next spin starts clean.
    """
    qtbot.mouseClick(controller.main_ui.spin_button, Qt.LeftButton)
    qtbot.mouseClick(controller.main_ui.c1_200_button, Qt.LeftButton)
    qtbot.mouseClick(controller.question_ui.choice1, Qt.LeftButton)

    qtbot.mouseClick(controller.answer_ui.next_turn, Qt.LeftButton)

    assert controller.main_game.isVisible()
    assert controller.question_prompt.isHidden()
    assert controller.answer_result.isHidden()
    assert controller.main_ui.spin_label.text() == ""
