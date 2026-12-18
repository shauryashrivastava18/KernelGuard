import unittest
from event_handler import EventHandler


class TestEventHandler(unittest.TestCase):

    def setUp(self):
        self.handler = EventHandler()

    def test_store_event(self):
        event = {
            "pid": 1234,
            "process": "python",
            "filename": "/usr/bin/python3"
        }

        self.handler.handle(event)

        self.assertEqual(len(self.handler.get_events()), 1)

    def test_event_details(self):
        event = {
            "pid": 1234,
            "process": "python",
            "filename": "/usr/bin/python3"
        }

        self.handler.handle(event)

        stored = self.handler.get_events()[0]

        self.assertEqual(stored["pid"], 1234)
        self.assertEqual(stored["process"], "python")
        self.assertEqual(stored["filename"], "/usr/bin/python3")

    def test_clear_events(self):
        event = {
            "pid": 1234,
            "process": "python",
            "filename": "/usr/bin/python3"
        }

        self.handler.handle(event)
        self.handler.clear()

        self.assertEqual(len(self.handler.get_events()), 0)

    def test_invalid_event(self):
        with self.assertRaises(ValueError):
            self.handler.handle({"pid": 1234})


if __name__ == "__main__":
    unittest.main()
