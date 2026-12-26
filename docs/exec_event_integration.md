# KernelGuard – Process Event Integration Reference

## Purpose
Defines the event structure shared between the eBPF process monitor and Python BCC controller.

## Event Structure

| Field | Type | Offset |
|---|---|---:|
| pid | u32 | 0 |
| uid | u32 | 4 |
| timestamp_ns | u64 | 8 |
| comm | char[16] | 16 |
| filename | char[256] | 32 |
| filename_length | u32 | 288 |
| filename_may_be_truncated | u32 | 292 |

**Total structure size: 296 bytes**

## Python Compatibility

The Python ctypes structure must use the same field order and types:

    class ExecEvent(Structure):
        _fields_ = [
            ("pid", c_uint32),
            ("uid", c_uint32),
            ("timestamp_ns", c_uint64),
            ("comm", c_char * 16),
            ("filename", c_char * 256),
            ("filename_length", c_uint32),
            ("filename_may_be_truncated", c_uint32)
        ]

## Integration Notes

1. Preserve field order and data types.
2. Decode comm and filename as strings.
3. filename_length excludes the null terminator.
4. A truncation value of 1 indicates possible truncation.
5. timestamp_ns represents monotonic kernel time.
6. The execve tracepoint captures execution attempts, not confirmed successful executions.

## Validation

Python ctypes layout verification confirmed all field offsets and a total size of 296 bytes.

## Status
Event structure compatibility verified locally.

## C Structure Verification

The C structure layout was independently verified using GCC with offsetof() and sizeof().

Results:
- All seven field offsets matched the expected values.
- Total C structure size: 296 bytes.
- Total Python structure size: 296 bytes.

Conclusion: The C and Python event structures have matching layouts on the tested environment.
