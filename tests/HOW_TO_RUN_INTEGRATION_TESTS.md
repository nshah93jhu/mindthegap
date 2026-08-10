# How to Run the Integration Tests

## 1. Activate your environment
```
conda activate mindthegap-env
```

## 2. Install what's needed (one time)
```
pip install pytest pytest-qt pytest-html
```
`pandas` and `PyQt5` should already be in your `environment.yml`.

## 3. Copy these files into the project
Same layout as before - drop these in at the project root (same level as
`controller.py`):
```
conftest.py
pytest.ini
tests/helpers.py
tests/integration/test_integration.py
```

## 4. Run them
```
pytest tests/integration -v
```
Or, to run everything including your existing `*_test.py` unit tests too:
```
pytest -v
```

## 5. Generate the HTML report for the demo
```
pytest tests/integration --html=tests/report.html --self-contained-html
```
Double-click `tests/report.html` to open it in your browser.

---

## What's actually being tested

**`TestLoadingQuestionsFromLocalData`** - `DatabaseManager` correctly loads
and joins `local_data.json`, and `get_fandoms()` returns every fandom in it.
This is the current runtime replacement for "load from MySQL" - the app
reads a pre-exported JSON snapshot rather than querying MySQL directly at
startup (`jsonexport.py` is the one-off script that produces that snapshot).
There's also no code path yet that writes dispatched/used questions back out
anywhere, so "saving dispatched questions" doesn't have anything to
integration-test until that's built.

**`TestLoadingAFullGameBoard`** - `DatabaseManager` → `Session` →
`GameBoard` → `Category` → `Question`, confirming both rounds get 6
categories of 5 questions each, and Round 2 questions are worth double.

**`TestStartingANewSession`** - Drives `Controller.start_game()` from real
start-screen widgets: multiplayer vs. single-player, the validation that
rejects a mismatched player-count/mode combo, and that the checked fandom
button actually determines which categories load.

**`TestWheelSectorIntegration`** - `Session.rebuild_wheel_sectors()` +
`SpinningWheel` + the real category names pulled from the board end up on
the wheel widget; single-player mode correctly drops Opponent's Choice and
Lose Turn sectors (no opponent, no turn to pass).

**`TestAudioControllerIntegration`** - `AudioPlayer` resolves real file
paths relative to the module and doesn't crash without audio hardware/files
(exactly the sandbox environment these tests run in), and the mute button is
actually wired to it.

**`TestButtonWiringEndToEnd`** - Clicks the *real* `c3_600_button` /
`c5_1000_button` PushButtons (not calling `select_question()` directly),
catching the classic Python closure bug where a `for` loop's `connect()`
lambdas all end up bound to the same last value.

**`TestColorSchemeIntegration`** - The theme button cycles blue → purple →
green → blue and actually restyles real category button stylesheets.
