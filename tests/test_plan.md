# KernelGuard Testing Plan

## 1. Process Monitoring
- Verify that process execution events are detected.
- Check whether the correct PID is captured.
- Verify that process details are displayed correctly.

## 2. Network Monitoring
- Test TCP connection event detection.
- Verify that network event information is recorded.

## 3. File Monitoring
- Test file write event detection.
- Verify that file activity is logged.

## 4. PID Filtering
- Check whether selected process IDs can be filtered.
- Verify that unrelated process events are ignored.

## 5. Error Handling
- Test invalid configuration handling.
- Verify that errors are logged properly.