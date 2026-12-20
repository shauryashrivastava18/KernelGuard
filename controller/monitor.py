from bcc import BPF
from ctypes import c_int, c_uint

from event_handler import EventHandler
from pid_filter import PIDFilter


class ProcessMonitor:

    def __init__(self, source_path="ebpf/exec_monitor.c", target_pid=None):

        if target_pid is not None:
            if isinstance(target_pid, bool) or not isinstance(target_pid, int) or target_pid <= 0:
                raise ValueError("Target PID must be a positive integer")

        with open(source_path, "r", encoding="utf-8") as file:
            source = file.read()

        self.bpf = BPF(text=source)

        self.event_handler = EventHandler()
        self.pid_filter = PIDFilter(target_pid)
        self.events = []

        selected_pid = target_pid if target_pid is not None else 0

        self.bpf["target_pid"][c_int(0)] = c_uint(selected_pid)

        print(f"Kernel PID filter configured: {selected_pid}")

    def handle_event(self, cpu, data, size):

        event = self.bpf["events"].event(data)

        result = {
            "pid": event.pid,
            "process": event.comm.decode(errors="replace"),
            "filename": event.filename.decode(errors="replace"),
        }

        if not self.pid_filter.should_monitor(result["pid"]):
            return

        self.events.append(result)
        self.event_handler.handle(result)

    def start(self):

        print("KernelGuard process monitoring started...")

        self.bpf["events"].open_perf_buffer(self.handle_event)

        try:
            while True:
                self.bpf.perf_buffer_poll()

        except KeyboardInterrupt:
            print("\nMonitoring stopped.")


if __name__ == "__main__":
    monitor = ProcessMonitor()
    monitor.start()
