import unittest
from unittest.mock import MagicMock, patch

from monitor import ProcessMonitor


class TestProcessMonitor(unittest.TestCase):

    @patch("monitor.BPF")
    def test_monitor_initialization(self, mock_bpf):
        mock_bpf.return_value = {
            "events": MagicMock(),
            "target_pid": MagicMock()
        }

        monitor = ProcessMonitor()

        self.assertIsNotNone(monitor.bpf)
        self.assertEqual(monitor.events, [])

    @patch("monitor.BPF")
    def test_event_handler(self, mock_bpf):
        mock_event = MagicMock()
        mock_event.pid = 1234
        mock_event.comm = b"python"
        mock_event.filename = b"/usr/bin/python3"

        mock_bpf.return_value = {
            "events": MagicMock(),
            "target_pid": MagicMock()
        }

        monitor = ProcessMonitor()

        monitor.bpf["events"].event.return_value = mock_event

        monitor.handle_event(0, b"test", 10)

        self.assertEqual(len(monitor.events), 1)
        self.assertEqual(monitor.events[0]["pid"], 1234)
        self.assertEqual(monitor.events[0]["process"], "python")


if __name__ == "__main__":
    unittest.main()
