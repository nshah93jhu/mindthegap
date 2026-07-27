################################################################################################
# conftest.py
#
# Purpose: pytest automatically loads this file before running any tests.
# It makes sure Python can find and import our project's source files
# (controller.py, data_loading.py, etc.) when running tests from the
# tests/ folder, since this project does not use a formal installable
# package structure.
################################################################################################
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Qt needs a display to draw windows on. In CI/headless environments (and
# during the automated test run) there isn't a real screen, so we tell Qt
# to use its "offscreen" platform, which renders invisibly but still lets
# us click buttons and check labels/text programmatically.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
