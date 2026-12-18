# KernelGuard Project Architecture

KernelGuard is an eBPF-powered runtime security sandbox designed to monitor system activities in Linux environments.

## Core Components

1. Process Monitoring: Tracks process execution using execve system calls.
2. Network Monitoring: Observes outgoing network connection attempts.
3. File Monitoring: Tracks file write operations.
4. Python Controller: Loads eBPF programs and receives kernel events.
5. PID Filtering: Filters monitoring events based on process identifiers.
6. Event Logging: Records system activities for security auditing.

## Technology Stack

- Python
- C Programming
- Linux eBPF
- BCC Library
- Git and GitHub

## Project Goal

The main goal is to build a lightweight runtime monitoring system that helps identify suspicious system activities.