import unittest
from pid_filter import PIDFilter


class TestPIDFilter(unittest.TestCase):

    def test_matching_pid(self):
        pid_filter = PIDFilter(1234)
        self.assertTrue(pid_filter.should_monitor(1234))

    def test_different_pid(self):
        pid_filter = PIDFilter(1234)
        self.assertFalse(pid_filter.should_monitor(5678))

    def test_no_target_pid(self):
        pid_filter = PIDFilter()
        self.assertTrue(pid_filter.should_monitor(1234))

    def test_set_target_pid(self):
        pid_filter = PIDFilter()
        pid_filter.set_target_pid(5678)
        self.assertTrue(pid_filter.should_monitor(5678))

    def test_invalid_pid(self):
        pid_filter = PIDFilter()

        with self.assertRaises(ValueError):
            pid_filter.set_target_pid(-1)

    def test_zero_pid(self):
        pid_filter = PIDFilter()
        with self.assertRaises(ValueError):
            pid_filter.set_target_pid(0)

    def test_boolean_pid(self):
        pid_filter = PIDFilter()
        with self.assertRaises(ValueError):
            pid_filter.set_target_pid(True)

    def test_string_pid(self):
        pid_filter = PIDFilter()
        with self.assertRaises(ValueError):
            pid_filter.set_target_pid("1234")
if __name__ == "__main__":
    unittest.main()
