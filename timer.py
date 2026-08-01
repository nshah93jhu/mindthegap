import time


class Timer:
    def __init__(self, interval=30000):
        self.__time_interval = interval  # milliseconds
        self.__start_time = None
        self.__is_running = False

    def start_timer(self):
        if not self.__is_running:
            self.__start_time = time.monotonic()
            self.__is_running = True

    def stop(self):
        self.__start_time = None
        self.__is_running = False
        self.__time_interval = 30000

    def is_running(self):
        return self.__is_running

    def is_expired(self):
        if not self.__is_running:
            return False

        elapsed_ms = (time.monotonic() - self.__start_time) * 1000
        return elapsed_ms >= self.__time_interval

    def remain_time(self):
        if not self.__is_running:
            return 0

        elapsed_ms = (time.monotonic() - self.__start_time) * 1000
        remaining = self.__time_interval - elapsed_ms
        return max(0, int(remaining))
