################################################################################################
# Unit tests for data_loading.py
#
# Purpose: These tests validate the Database subsystem's query-building logic
# and its fallback behavior when the MySQL server is unreachable, WITHOUT
# requiring an actual MySQL server to be running. This is done by faking
# ("mocking") the database cursor and connection objects.
#
################################################################################################
from unittest.mock import MagicMock, patch
import data_loading


def test_get_categories_builds_correct_query():
    """
    Pre-conditions: a fake cursor is supplied instead of a real database
    cursor.
    Post-conditions: get_categories() executes the expected SQL SELECT
    statement with the given fandom as a parameter, and returns whatever
    rows the cursor provides.
    """
    fake_cursor = MagicMock()
    fake_cursor.fetchall.return_value = [(1, "Spells"), (2, "Potions")]

    result = data_loading.get_categories(fake_cursor, "Harry Potter")

    fake_cursor.execute.assert_called_once_with(
        "SELECT category_id, name FROM categories WHERE fandom = %s",
        ("Harry Potter",),
    )
    assert result == [(1, "Spells"), (2, "Potions")]


def test_get_questions_builds_one_placeholder_per_category():
    """
    Post-conditions: get_questions() builds a query with exactly one SQL
    placeholder per category id passed in, and forwards those ids as the
    query parameters.
    """
    fake_cursor = MagicMock()
    fake_cursor.fetchall.return_value = [
        ("Spells", "What spell?", "Wingardium Leviosa", "Accio", "Reparo", 200)
    ]

    result = data_loading.get_questions(fake_cursor, [1, 2, 3])

    executed_query, executed_args = fake_cursor.execute.call_args[0]
    assert executed_query.count("%s") == 3
    assert executed_args == (1, 2, 3)
    assert result[0][5] == 200


@patch("data_loading.connection_db.connect_database")
def test_pull_question_list_falls_back_to_local_data_when_db_is_down(mock_connect):
    """
    Pre-conditions: connect_database() is mocked to behave as it does in
    real life when MySQL cannot be reached (returns (None, None)).
    Post-conditions: pull_question_list() does not crash. Instead it falls
    back to the built-in local trivia questions, and every row still has
    the expected 6 fields (category, question, answer, wrong1, wrong2,
    score).
    """
    mock_connect.return_value = (None, None)

    results = data_loading.pull_question_list("Harry Potter")

    assert len(results) > 0
    for row in results:
        assert len(row) == 6


@patch("data_loading.connection_db.disconnect_database")
@patch("data_loading.connection_db.connect_database")
@patch("data_loading.get_questions")
@patch("data_loading.get_categories")
def test_pull_question_list_uses_database_when_available(
    mock_get_categories, mock_get_questions, mock_connect, mock_disconnect
):
    """
    Pre-conditions: connect_database() is mocked to simulate a SUCCESSFUL
    connection (returns fake connection/cursor objects), and get_categories
    / get_questions are mocked with sample return data.
    Post-conditions: pull_question_list() calls get_categories and
    get_questions with the right arguments, disconnects afterward, and
    returns exactly the data those functions produced (rather than the
    local fallback data).
    """
    fake_connection = MagicMock()
    fake_cursor = MagicMock()
    mock_connect.return_value = (fake_connection, fake_cursor)
    mock_get_categories.return_value = [(1, "Spells"), (2, "Potions")]
    mock_get_questions.return_value = [
        ("Spells", "What spell?", "Wingardium Leviosa", "Accio", "Reparo", 200)
    ]

    results = data_loading.pull_question_list("Harry Potter")

    mock_get_categories.assert_called_once_with(fake_cursor, "Harry Potter")
    mock_get_questions.assert_called_once_with(fake_cursor, [1, 2])
    mock_disconnect.assert_called_once()
    assert results == mock_get_questions.return_value
