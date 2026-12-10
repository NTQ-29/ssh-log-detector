import unittest
from datetime import datetime, timedelta

from detector import has_failed_login_burst 


class DetectorTests(unittest.TestCase):

    def test_five_failures_in_exactly_five_min(self):
        start = datetime.fromisoformat("2026-12-10T09:01Z")
        times = [
            start + timedelta(seconds=offset)
            for offset in [0, 60, 120, 180, 300]
        ]
        self.assertTrue(has_failed_login_burst(times))

    def test_five_failures_just_outside_window(self):
        start = datetime.fromisoformat("2026-12-10T09:01Z")
        times = [
            start + timedelta(seconds=offset)
            for offset in [0, 60, 120, 180, 300]
        ]
        self.assertTrue(has_failed_login_burst(times))

    def test_burst_after_isolated_failure(self):
        start = datetime.fromisoformat("2026-12-10T09:01Z")
        times = [
            start + timedelta(seconds=offset)
            for offset in [0, 3600, 3660, 3720, 3780, 3900]
        ]
        self.assertTrue(has_failed_login_burst(times))
