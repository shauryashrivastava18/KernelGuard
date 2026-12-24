import unittest
from event_handler import EventHandler


class TestEventHandler(unittest.TestCase):

    def setUp(self):
        self.handler = EventHandler()

    def valid_event(self):
        return {
            "pid": 1234,
            "process": "python",
            "filename": "/usr/bin/python3"
        }

    def test_store_event(self):
        self.handler.handle(self.valid_event())
        self.assertEqual(len(self.handler.get_events()), 1)

    def test_event_details(self):
        self.handler.handle(self.valid_event())
        stored = self.handler.get_events()[0]

        self.assertEqual(stored["pid"], 1234)
        self.assertEqual(stored["process"], "python")
        self.assertEqual(stored["filename"], "/usr/bin/python3")

    def test_clear_events(self):
        self.handler.handle(self.valid_event())
        self.handler.clear()
        self.assertEqual(len(self.handler.get_events()), 0)

    def test_invalid_event_type(self):
        with self.assertRaises(TypeError):
            self.handler.handle("invalid")

    def test_missing_required_fields(self):
        with self.assertRaises(ValueError):
            self.handler.handle({"pid": 1234})

    def test_invalid_pid(self):
        for pid in [0, -1, True, "1234", None]:
            with self.subTest(pid=pid):
                event = self.valid_event()
                event["pid"] = pid
                with self.assertRaises(ValueError):
                    self.handler.handle(event)

    def test_invalid_process_name(self):
        for process in ["", "   ", None, 123]:
            with self.subTest(process=process):
                event = self.valid_event()
                event["process"] = process
                with self.assertRaises(ValueError):
                    self.handler.handle(event)

    def test_invalid_filename(self):
        for filename in ["", "   ", None, 123]:
            with self.subTest(filename=filename):
                event = self.valid_event()
                event["filename"] = filename
                with self.assertRaises(ValueError):
                    self.handler.handle(event)

    def test_input_changes_do_not_modify_stored_event(self):
        event = self.valid_event()
        self.handler.handle(event)

        event["process"] = "changed"

        stored = self.handler.get_events()[0]
        self.assertEqual(stored["process"], "python")

    def test_returned_changes_do_not_modify_stored_event(self):
        self.handler.handle(self.valid_event())

        returned_events = self.handler.get_events()
        returned_events[0]["process"] = "changed"

        stored = self.handler.get_events()[0]
        self.assertEqual(stored["process"], "python")


if __name__ == "__main__":
    unittest.main()
