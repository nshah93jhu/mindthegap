import unittest
import time
from timer import Timer


class TestTimer(unittest.TestCase):

    def test_timer_initialization(self):
        timer = Timer()
        self.assertFalse(timer.is_running())

    def test_start_timer(self):
        timer = Timer()
        timer.start_timer()
        self.assertTrue(timer.is_running())

    def test_stop(self):
        timer = Timer(interval=1000)
        timer.start_timer()
        timer.stop()
        self.assertFalse(timer.is_running())

        timer.start_timer()
        remaining_time = timer.remain_time()
        self.assertGreater(remaining_time, 29000)

    def test_is_expired(self):
        timer = Timer(interval=1000)  # 1 second, faster test
        timer.start_timer()

        time.sleep(0.2)
        self.assertFalse(timer.is_expired())

        time.sleep(1)
        self.assertTrue(timer.is_expired())

    def test_remain_time(self):
        timer = Timer(interval=30000)
        timer.start_timer()

        time.sleep(1)
        remaining_time = timer.remain_time()

        self.assertTrue(28000 < remaining_time <= 29000)


if __name__ == "__main__":
    unittest.main()
