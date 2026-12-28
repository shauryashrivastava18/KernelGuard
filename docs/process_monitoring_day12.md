# KernelGuard – Day 12 Progress Report

## Process Monitoring Regression Testing

### Tests Performed
1. Successfully compiled and loaded the eBPF execve monitoring program.
2. Tested executable commands: whoami, ls, date, uname and python3.
3. Verified PID, UID, kernel timestamp, process name and executable filename.
4. Checked filename length and truncation status.
5. Tested process replacement using Python os.execv().

### Results
All tested commands generated process execution events with valid metadata. Normal executable paths reported TRUNCATED=0.

The os.execv() test confirmed that the PID remained unchanged (703) while the executable changed from Python to whoami.

### Conclusion
Regression testing confirmed that the current eBPF process monitoring module continued to capture process execution details as expected.
