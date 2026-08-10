################################################################################################
# conftest.py
#
# Purpose: pytest loads this automatically before running any tests. It puts
# the project root on sys.path (so "import controller" etc. works from the
# tests/ subfolder) and forces Qt into offscreen mode so tests can run
# without a real display (CI, headless demo machines, etc.).
#
# Author: Nishi Shah
# Date: 7/27/2026
################################################################################################
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

# WheelWidget does custom QPainter work (rotated, word-wrapped text) that has
# been observed to segfault under the headless "offscreen" Qt platform after
# many widgets are created in one process (a rendering/font-cache issue in
# this environment, not a bug in game logic). None of these tests check
# pixels, so painting is disabled for the test run only.
from wheel_widget import WheelWidget  # noqa: E402

WheelWidget.paintEvent = lambda self, event: None
