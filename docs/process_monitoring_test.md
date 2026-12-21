# Process Monitoring Test Report

## Day 8 – execve Monitoring Validation

Tested the KernelGuard eBPF execve monitoring program using Ubuntu 24.04 on WSL2 with BCC.

### Tests Performed

1. Tested process execution using ls, whoami, date and uname.
2. Tested Python execution with command-line arguments.
3. Tested process replacement using Python os.execv().
4. Verified PID, UID, process name, executable filename and kernel timestamp.
5. Confirmed that events were received through the BCC perf buffer.

### Results

All tested executable commands generated the expected monitoring events.

The os.execv() test confirmed that the PID remained the same while the process name and executable filename changed after process replacement.

### Conclusion

The execve monitoring program successfully captured and reported the tested process execution events.
