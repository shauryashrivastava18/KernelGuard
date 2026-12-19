class PIDFilter:
    """Filter process events using a selected PID."""

    def __init__(self, target_pid=None):
        self.target_pid = None

        if target_pid is not None:
            self.set_target_pid(target_pid)

    def set_target_pid(self, pid):
        if isinstance(pid, bool) or not isinstance(pid, int) or pid <= 0:
            raise ValueError("PID must be a positive integer")

        self.target_pid = pid

    def should_monitor(self, pid):
        if self.target_pid is None:
            return True

        return pid == self.target_pid

    def filter_event(self, event):
        if not isinstance(event, dict):
            return False

        return self.should_monitor(event.get("pid"))
