import datetime as dt
import unittest
from unittest.mock import patch

import evening_guard as guard


class GuardTest(unittest.TestCase):
    def exercise(self, hour, minute, failures, dispatch_error=False):
        clock = dt.datetime(2026, 12, 19, hour, minute, tzinfo=guard.JST)
        requests = []

        def sleep(seconds):
            nonlocal clock
            clock += dt.timedelta(seconds=seconds)

        def request():
            requests.append(clock.strftime('%H:%M'))
            if dispatch_error:
                raise OSError("dispatch unavailable")

        with patch.object(guard, 'now', lambda: clock), patch.object(guard.time, 'sleep', sleep), \
                patch.object(guard, 'verify', side_effect=[ValueError('not live')] * failures + [None]), \
                patch.object(guard, 'dispatch', request), patch.object(guard.subprocess, 'run'):
            guard.run()
        return requests

    def test_evening_queue(self):
        self.assertEqual(self.exercise(18, 36, 1), ['20:00'])

    def test_late_queue(self):
        self.assertEqual(self.exercise(20, 53, 6), ['20:53', '21:03'])

    def test_already_live(self):
        self.assertEqual(self.exercise(21, 3, 0), [])

    def test_dispatch_error(self):
        self.assertEqual(self.exercise(23, 36, 6, True), ['23:36', '23:46'])

    def test_deadline(self):
        with self.assertRaises(SystemExit):
            self.exercise(23, 52, 2)
        self.assertEqual(self.exercise(0, 16, 1), [])


if __name__ == '__main__':
    unittest.main()
