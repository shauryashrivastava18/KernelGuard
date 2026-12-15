# KernelGuard – eBPF-Powered Runtime Security Sandbox

## Project Overview

KernelGuard is an eBPF-powered runtime security sandbox designed to monitor and protect systems from potentially malicious Python scripts. Running untrusted Python code, such as downloaded packages or external scripts, can expose a system to security risks, including unauthorized network connections, suspicious process execution, and unauthorized file modifications.

KernelGuard aims to address these risks by monitoring system-level activities directly through the Linux kernel using eBPF (Extended Berkeley Packet Filter). Instead of relying only on restrictions within the Python environment, it uses kernel-level monitoring to observe system calls made by targeted Python processes and identify potentially harmful activities.

The project aims to provide a lightweight, terminal-based security solution that can monitor suspicious behavior and enforce configurable security policies.

## Problem Statement

Untrusted Python scripts can execute with the permissions of the user running them. This creates potential risks such as unauthorized network access, reverse shell attempts, and malicious file modifications.

Traditional sandboxing approaches may introduce additional overhead or may not provide sufficient protection against certain attacks. KernelGuard explores a kernel-level approach to monitoring and controlling these activities.

## Proposed Solution

KernelGuard uses eBPF programs to monitor selected system-level operations. A Python-based controller manages the eBPF programs, applies security policies, and displays alerts through a command-line interface.

The system is designed to:

- Monitor process execution and selected system calls.
- Detect unauthorized network connection attempts.
- Monitor file write operations.
- Track specific Python processes using PID filtering and cgroups integration.
- Apply configurable security policies.
- Generate alerts when suspicious activities are detected.
- Block unauthorized operations where supported by the implemented kernel hooks.

## Key Modules

1. **eBPF C Programs:** Kernel-level programs responsible for monitoring selected system calls and security-related activities.

2. **Python BPF Controller:** Uses the BCC library to compile, load, and manage eBPF programs.

3. **Process Monitoring:** Uses PID filtering and cgroups integration to monitor targeted Python processes.

4. **Policy Engine:** Uses JSON-based configuration to define permitted network connections and file access rules.

5. **Security CLI:** Provides a terminal-based interface for running scripts with security options and displaying monitoring alerts.

## Technology Stack

- **Programming Languages:** Python, C
- **Kernel Technology:** eBPF
- **eBPF Framework:** BCC (BPF Compiler Collection)
- **Operating System:** Linux
- **Process Isolation:** cgroups
- **Configuration:** JSON
- **CLI:** argparse
- **Version Control:** Git and GitHub

## Planned Development

The project is planned across four development weeks:

- **Week 1:** eBPF fundamentals, process execution monitoring, and initial BCC integration.
- **Week 2:** Network and file-system monitoring, PID filtering, and interception auditing.
- **Week 3:** Active blocking of unauthorized operations and implementation of a JSON-based policy engine.
- **Week 4:** Systemd service integration, CLI improvements, testing, and final refinements.

## Expected Outcome

The expected outcome is a lightweight, kernel-level runtime security tool that monitors untrusted Python scripts, identifies suspicious system activities, and enforces configurable security policies.

KernelGuard aims to provide a practical approach to improving runtime security through Linux kernel monitoring and Python-based management.

## Project Status

Currently in the initial setup and planning phase. Implementation will proceed according to the assigned development tasks.
