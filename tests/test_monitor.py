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

    @patch("monitor.BPF")
    def test_event_handler_ignores_wrong_pid(self, mock_bpf):
        mock_event = MagicMock()
        mock_event.pid = 5678
        mock_event.comm = b"python"
        mock_event.filename = b"/usr/bin/python3"

        mock_bpf.return_value = {
            "events": MagicMock(),
            "target_pid": MagicMock()
        }

        monitor = ProcessMonitor(target_pid=1234)
        monitor.bpf["events"].event.return_value = mock_event
        monitor.handle_event(0, b"test", 10)

        self.assertEqual(len(monitor.events), 0)
        self.assertEqual(len(monitor.event_handler.events), 0)

    def test_monitor_rejects_boolean_pid(self):
        with self.assertRaises(ValueError):
            ProcessMonitor(target_pid=True)


if __name__ == "__main__":
    unittest.main()
