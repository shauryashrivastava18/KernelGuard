class EventHandler:
    """Process and store events received from eBPF."""

    def __init__(self):
        self.events = []

    def handle(self, event):
        """Store a process event."""
        if not isinstance(event, dict):
            raise TypeError("Event must be a dictionary")

        required_fields = {"pid", "process", "filename"}

        if not required_fields.issubset(event):
            raise ValueError("Event is missing required fields")

        self.events.append(event)

        print(
            f"PID: {event['pid']} | "
            f"Process: {event['process']} | "
            f"File: {event['filename']}"
        )

    def get_events(self):
        return list(self.events)

    def clear(self):
        self.events.clear()
