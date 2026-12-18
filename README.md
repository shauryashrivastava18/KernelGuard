# KernelGuard – eBPF-Powered Runtime Security Sandbox

## Overview

KernelGuard is a Linux runtime monitoring project that uses eBPF and BCC to observe process execution events.

## Features

- Linux process execution monitoring.
- eBPF-based system call tracing.
- Python controller for loading and managing eBPF programs.
- Process event handling and storage.
- Target PID filtering.
- Unit tests for monitoring and event handling.
- Preliminary performance benchmarking.

## Project Structure

- ebpf/: eBPF monitoring programs.
- controller/: Python monitoring and control modules.
- tests/: Unit and performance tests.
- docs/: Weekly project reports.
- policies/: Runtime security policies.

## Technologies

- Python
- C
- Linux eBPF
- BCC
- Ubuntu WSL2
- Git and GitHub

## Current Status

Basic process execution monitoring and PID filtering have been implemented. Kernel-side PID filtering is awaiting final live verification.

## Testing

Run the unit tests using:

python3 -m unittest discover -s tests -v

## Project Goal

The goal is to build a lightweight runtime security monitoring system that observes process activity using eBPF.
