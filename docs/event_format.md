# KernelGuard Event Format

KernelGuard uses a common event format to exchange monitoring information between eBPF programs and the Python controller.

## Event Structure

Each monitoring event should contain the following information:

- Event Type: Type of system activity being monitored.
- Process ID: PID of the process generating the event.
- Process Name: Name of the associated process.
- Timestamp: Time when the event occurred.
- Event Details: Additional information about the activity.

## Supported Event Types

1. execve: Process execution monitoring.
2. tcp_connect: Network connection monitoring.
3. vfs_write: File write activity monitoring.

## Integration

All monitoring modules should follow a consistent event structure so that the Python controller can process and display events correctly.