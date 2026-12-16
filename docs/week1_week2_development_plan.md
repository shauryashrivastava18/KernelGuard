# KernelGuard Development Plan

## Week 1: eBPF Foundations

- Set up Linux and BCC environment.
- Develop basic eBPF C program.
- Implement execve syscall monitoring.
- Integrate Python BCC controller.
- Display intercepted events in terminal.

## Week 2: Syscall Hooking

- Implement tcp_connect monitoring.
- Implement vfs_write monitoring.
- Add target PID filtering.
- Perform interception audit.
- Test performance and event logging.

## Team Responsibilities

- Member 1: Python BCC Controller and Integration.
- Member 2: eBPF C Programming and Process Monitoring.
- Member 3: Network and File System Monitoring.
- Member 4: PID Filtering, Testing and Documentation.

## Project Goal

Develop a Linux kernel-level runtime security
sandbox using Python, BCC and eBPF.