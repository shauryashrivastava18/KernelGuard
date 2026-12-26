# KernelGuard Event Data Format

## Process Events
- Event type: process_exec
- PID: Process ID
- PPID: Parent Process ID
- Command: Executed process name

## Network Events
- Event type: tcp_connect
- PID: Process ID
- Destination IP: Remote IP address
- Destination Port: Remote port

## File Events
- Event type: file_write
- PID: Process ID
- File Path: Accessed file path
- Operation: File write operation

## Common Event Fields
- Timestamp
- Event Type
- Process ID
- Process Name

All monitoring modules should follow a consistent event structure.