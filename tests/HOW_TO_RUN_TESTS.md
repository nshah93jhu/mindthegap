# How to Run the Unit Tests (step by step)

These steps assume you already have the `mindthegap-env` Anaconda environment
set up from the README.

## 1. Open your Anaconda Prompt / VSCode terminal
Make sure your terminal shows `(mindthegap-env)` at the start of the line.
If it doesn't, run:
```
conda activate mindthegap-env
```

## 2. Install two extra packages (one-time only)
These let Python simulate clicking buttons and checking results automatically.
```
pip install pytest pytest-qt pytest-html
```

## 3. Copy the new files into the project
Add these to your project folder (same level as `controller.py`):
```
conftest.py
pytest.ini
tests/test_controller.py
tests/test_data_loading.py
```
So your folder looks like:
```
mindthegap-skeletal-basicui/
├── conftest.py          <- new
├── pytest.ini           <- new
├── controller.py
├── data_loading.py
├── connection_db.py
├── main.py
├── ...
└── tests/               <- new folder
    ├── test_controller.py
    └── test_data_loading.py
```

## 4. Run the tests
In the terminal, `cd` into the project folder, then type:
```
pytest -v
```
That's it! You'll see a green list of checkmarks (or PASSED) if everything
works. It runs in under a second — no need to open the game window or the
database yourself, the tests do it for you automatically.

## 5. (Optional) Make a pretty report to show on screen during the demo
```
pytest --html=tests/report.html --self-contained-html
```
Then just double-click `tests/report.html` to open it in your browser. It
shows a nice summary page with green PASSED rows you can put on screen.

## 6. Push it to GitHub
Once it's running on your machine, add/commit/push like normal:
```
git add conftest.py pytest.ini tests/
git commit -m "Add unit tests for controller and data_loading subsystems"
git push
```

---

## What do these tests actually check?
- **tests/test_controller.py** — clicks the Spin button, a category button, an
  answer choice, and Next Turn (just like a real player), and checks that the
  Main Game, Question Prompt, and Answer Result windows correctly show/hide
  and pass data to each other. This is the "messaging between subsystems"
  the rubric is asking about.
- **tests/test_data_loading.py** — checks that the database-query functions
  build the correct SQL, and that the app safely falls back to local test
  data if the MySQL server isn't reachable (a stub/driver-style test, since
  we don't want the tests to depend on a live database).

No real database, and no visible window, is needed to run these — that's
intentional, so anyone on the team (or the grader) can run them instantly.
