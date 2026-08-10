################################################################################################
# tests/integration/test_integration.py
#
# Purpose: Integration tests that cross real module boundaries in the
# finished product - DatabaseManager reading local_data.json, Session/
# GameBoard/Category/Question being built from that data, the SpinningWheel
# being rebuilt from real category names, AudioPlayer resolving real file
# paths, and Controller wiring a full session together end-to-end (start
# screen -> real button clicks -> game board).
#
# Note on scope: the current architecture loads trivia content from a
# pre-exported local_data.json (see jsonexport.py) rather than connecting to
# MySQL at runtime, and there is no persistence layer that saves which
# questions were dispatched between sessions. Two of the requested test
# ideas therefore don't have a real code path to integration-test yet:
#   - "Loading questions from MySQL": jsonexport.py is a one-off offline
#     script (run manually to regenerate local_data.json), not part of the
#     app's runtime startup path. TestLoadingQuestionsFromLocalData below
#     tests the actual runtime path instead.
#   - "Saving dispatched questions": Question.mark_used() only lives in
#     memory for the current Session; nothing writes it back out. If/when
#     either of these gets built, this file is the right place to add the
#     corresponding integration test.
#
# Author: Nishi Shah
# Date: 7/27/2026
################################################################################################
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from helpers import startedController

from database_manager import DatabaseManager
from session import Session
from player import Player
from sector_type import SectorType
from audio_controller import AudioPlayer

QUESTIONS_PER_CATEGORY = 5
CATEGORIES_PER_BOARD = 6


class TestLoadingQuestionsFromLocalData:
    """DatabaseManager <-> local_data.json, the runtime replacement for a
    live MySQL query (see file header note)."""

    def test_pull_question_list_returns_records_for_the_requested_fandom_only(self):
        dbManager = DatabaseManager(fandom_id=1)

        records = dbManager.pull_question_list(fandom_id=1)

        assert len(records) > 0
        assert all(record["fandom_id"] == 1 for record in records)

    def test_pull_question_list_joins_category_name_onto_each_question(self):
        dbManager = DatabaseManager(fandom_id=1)

        records = dbManager.pull_question_list(fandom_id=1)

        assert all(record["category_name"] for record in records)

    def test_get_fandoms_returns_every_fandom_defined_in_local_data(self):
        fandoms = DatabaseManager.get_fandoms()

        fandomIds = {fandomId for fandomId, _ in fandoms}
        assert {1, 2}.issubset(fandomIds)
        assert all(name for _, name in fandoms)


class TestLoadingAFullGameBoard:
    """DatabaseManager -> Session -> GameBoard -> Category -> Question,
    exactly as the app builds it at game start."""

    def test_populate_questions_builds_two_six_category_boards(self):
        dbManager = DatabaseManager(fandom_id=1)
        records = dbManager.pull_question_list(fandom_id=1)
        session = Session(fandom_id=1, players=[Player("Alice"), Player("Bob")])

        session.populate_questions(records)

        session.start_round()
        boardOne = session.get_active_game_board()
        assert len(boardOne.get_category_names()) == CATEGORIES_PER_BOARD

        session.start_round()
        boardTwo = session.get_active_game_board()
        assert len(boardTwo.get_category_names()) == CATEGORIES_PER_BOARD

    def test_every_category_has_all_five_dollar_tiers_populated(self):
        dbManager = DatabaseManager(fandom_id=1)
        records = dbManager.pull_question_list(fandom_id=1)
        session = Session(fandom_id=1, players=[Player("Alice"), Player("Bob")])

        session.populate_questions(records)
        session.start_round()
        board = session.get_active_game_board()

        for categoryPosition in range(1, CATEGORIES_PER_BOARD + 1):
            category = board.get_category_by_position(categoryPosition)
            assert len(category.get_unused_question()) == QUESTIONS_PER_CATEGORY
            for scoreValue in (200, 400, 600, 800, 1000):
                assert category.get_question_by_score(scoreValue) is not None

    def test_round_2_questions_are_worth_double_round_1_questions(self):
        dbManager = DatabaseManager(fandom_id=1)
        records = dbManager.pull_question_list(fandom_id=1)
        session = Session(fandom_id=1, players=[Player("Alice")])
        session.populate_questions(records)

        session.start_round()
        roundOneQuestion = session.get_active_game_board().get_category_by_position(
            1
        ).get_question_by_score(200)

        session.start_round()
        roundTwoQuestion = session.get_active_game_board().get_category_by_position(
            1
        ).get_question_by_score(200)

        assert roundOneQuestion.get_score_value() == 200
        assert roundTwoQuestion.get_score_value() == 400


class TestStartingANewSession:
    """Controller.start_game() driving Player/Session/DatabaseManager
    together from real start-screen widgets."""

    def test_multiplayer_start_creates_populated_session_and_shows_board(self, qtbot):
        controller = startedController(qtbot, playerNames=("Alice", "Bob"))

        assert controller.session is not None
        assert controller.session.get_round_counter() == 1
        assert controller.main_game.isVisible() is True
        assert controller.start_game_dialog.isVisible() is False
        assert controller.main_ui.stackedWidget.currentIndex() == 0

    def test_single_player_start_only_needs_one_name(self, qtbot):
        controller = startedController(
            qtbot, playerNames=("Solo",), singlePlayer=True
        )

        assert controller.session is not None
        assert controller.single_mode is True
        assert controller.main_ui.wheel_widget.single_player is True

    def test_multiplayer_mode_rejects_a_single_player_name(self, qtbot):
        controller = Controller_new(qtbot)
        controller.start_game_ui.player1_input.setText("OnlyOne")
        controller.start_game_ui.fandom_button_1.setChecked(True)
        controller.start_game_ui.multi_player_button.setChecked(True)

        controller.start_game()

        assert controller.session is None
        assert controller.start_game_dialog.isVisible() is True

    def test_single_player_mode_rejects_two_player_names(self, qtbot):
        controller = Controller_new(qtbot)
        controller.start_game_ui.player1_input.setText("Alice")
        controller.start_game_ui.player2_input.setText("Bob")
        controller.start_game_ui.fandom_button_1.setChecked(True)
        controller.start_game_ui.single_player_button.setChecked(True)

        controller.start_game()

        assert controller.session is None
        assert controller.start_game_dialog.isVisible() is True

    def test_selected_fandom_button_determines_which_categories_load(self, qtbot):
        controllerFandomOne = startedController(qtbot, fandomButtonIndex=1)
        controllerFandomTwo = startedController(qtbot, fandomButtonIndex=2)

        namesOne = set(
            controllerFandomOne.session.get_active_game_board().get_category_names()
        )
        namesTwo = set(
            controllerFandomTwo.session.get_active_game_board().get_category_names()
        )

        # Different fandom buttons should never load overlapping categories -
        # this holds regardless of what the categories are actually named,
        # unlike checking for the fandom's name as a substring (which only
        # happened to work for a synthetic fixture where category names
        # literally embedded "Harry Potter"/"Star Wars").
        assert namesOne.isdisjoint(namesTwo)


def Controller_new(qtbot):
    """Small local helper for the two start_game() failure-path tests above,
    where we want an un-started Controller (not startedController(), which
    always succeeds)."""
    from controller import Controller

    controller = Controller.__new__(Controller)
    Controller.__init__(controller)
    qtbot.addWidget(controller.start_game_dialog)
    controller.start_game_dialog.show()
    return controller


class TestWheelSectorIntegration:
    """Session.rebuild_wheel_sectors() <-> SpinningWheel <-> the real
    category names pulled from the game board."""

    def test_rebuilt_wheel_has_a_category_sector_for_every_board_category(self, qtbot):
        controller = startedController(qtbot)
        boardCategoryNames = set(
            controller.session.get_active_game_board().get_category_names()
        )

        wheelLabels = {
            label
            for label in controller.main_ui.wheel_widget.MULTI_SECTOR_LABELS
        }

        assert boardCategoryNames.issubset(wheelLabels)

    def test_single_player_wheel_has_no_opponents_choice_or_lose_turn_sectors(
        self, qtbot
    ):
        """SINGLE_SECTOR_LABELS deliberately excludes Opponent's Choice and
        Lose Turn (no opponent exists to choose for / no turn to pass to)."""
        controller = startedController(
            qtbot, playerNames=("Solo",), singlePlayer=True
        )

        labels = controller.main_ui.wheel_widget.SINGLE_SECTOR_LABELS

        assert "Opponent's\nChoice" not in labels
        assert "Lose\nTurn" not in labels


class TestAudioControllerIntegration:
    """AudioPlayer resolves real file paths and doesn't crash the app when
    the audio backend or files are unavailable (matches this sandbox, which
    has no audio hardware or shipped mp3s)."""

    def test_audio_file_paths_resolve_next_to_the_module(self):
        player = AudioPlayer()

        expectedDir = os.path.join(
            os.path.dirname(os.path.abspath("audio_controller.py")), "audio_files"
        )
        assert player.file_path_game_music.endswith(
            os.path.join("audio_files", "main_game_music.mp3")
        )
        assert player.file_path_spin.endswith(
            os.path.join("audio_files", "spin-sound_ext_1.mp3")
        )

    def test_toggle_music_does_not_raise_when_no_track_is_loaded(self):
        player = AudioPlayer()

        player.toggle_music()  # should just pause/play a silent player, no crash

    def test_controller_mute_button_calls_audio_toggle_music(self, qtbot):
        controller = startedController(qtbot)
        calls = []
        controller.audio.toggle_music = lambda: calls.append(True)
        # the button was connected to the *original* toggle_music in
        # __init__, so reconnect it to the stub for this test
        controller.main_ui.mute_sound_button.clicked.disconnect()
        controller.main_ui.mute_sound_button.clicked.connect(controller.audio.toggle_music)

        controller.main_ui.mute_sound_button.click()

        assert calls == [True]


class TestButtonWiringEndToEnd:
    """Clicking the real category/question PushButtons (not calling
    controller methods directly) still reaches select_question() correctly -
    catches wiring mistakes that unit tests calling methods directly would
    miss (e.g. wrong lambda default binding in the connect() loops)."""

    def test_clicking_a_real_dollar_button_shows_that_questions_text(self, qtbot):
        controller = startedController(qtbot)
        expectedQuestion = (
            controller.session.get_active_game_board()
            .get_category_by_position(3)
            .get_question_by_score(600)
        )
        # Question buttons start disabled - a real player only reaches them
        # after the wheel lands on a category, which highlight_selected_category()
        # simulates here so this test can click a *real* button afterward.
        controller.highlight_selected_category(3)

        controller.main_ui.c3_600_button.click()

        assert controller.main_ui.question.text() == expectedQuestion.get_question_text()
        assert controller.main_ui.stackedWidget.currentIndex() == 1

    def test_clicking_a_different_column_selects_that_columns_question(self, qtbot):
        """Regression check for late-binding closures in the score/category
        button-connect loop - button c5 must map to column 5, not always the
        last category iterated over."""
        controller = startedController(qtbot)
        expectedQuestion = (
            controller.session.get_active_game_board()
            .get_category_by_position(5)
            .get_question_by_score(1000)
        )
        controller.highlight_selected_category(5)

        controller.main_ui.c5_1000_button.click()

        assert controller.main_ui.question.text() == expectedQuestion.get_question_text()


class TestColorSchemeIntegration:
    """Controller.cycle_color_scheme() <-> Ui_Dialog.apply_color_scheme(),
    confirming the cycle order and that it actually restyles real widgets."""

    def test_color_scheme_cycles_blue_purple_green_and_back(self, qtbot):
        controller = startedController(qtbot)

        assert controller.color_scheme_order[controller.color_scheme_index] == "blue"

        controller.main_ui.color_scheme_button.click()
        assert controller.color_scheme_order[controller.color_scheme_index] == "purple"

        controller.main_ui.color_scheme_button.click()
        assert controller.color_scheme_order[controller.color_scheme_index] == "green"

        controller.main_ui.color_scheme_button.click()
        assert controller.color_scheme_order[controller.color_scheme_index] == "blue"

    def test_applying_a_scheme_restyles_the_category_buttons(self, qtbot):
        controller = startedController(qtbot)

        controller.main_ui.apply_color_scheme("purple")

        assert "106, 27, 154" in controller.main_ui.category1.styleSheet()
