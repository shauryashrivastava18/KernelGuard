import copy


class EventHandler:
    """Process and store events received from eBPF."""

    def __init__(self):
        self.events = []

    def handle(self, event):
        """Validate and store a process event."""

        if not isinstance(event, dict):
            raise TypeError("Event must be a dictionary")

        required_fields = {"pid", "process", "filename"}

        if not required_fields.issubset(event):
            raise ValueError("Event is missing required fields")

        pid = event["pid"]
        process = event["process"]
        filename = event["filename"]

        if isinstance(pid, bool) or not isinstance(pid, int) or pid <= 0:
            raise ValueError("PID must be a positive integer")

        if not isinstance(process, str) or not process.strip():
            raise ValueError("Process name must be non-empty text")

        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("Filename must be non-empty text")

        self.events.append(copy.deepcopy(event))

        print(
            f"PID: {pid} | "
            f"Process: {process} | "
            f"File: {filename}"
        )

    def get_events(self):
        return copy.deepcopy(self.events)

    def clear(self):
        self.events.clear()
