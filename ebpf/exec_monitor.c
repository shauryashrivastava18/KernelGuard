#include <uapi/linux/ptrace.h>

#define TASK_COMM_LEN 16
#define FILENAME_LEN 256

// Stores details about a process attempting to execute a program.
struct exec_event {
    u32 pid;
    u32 uid;
    u64 timestamp_ns;
    char comm[TASK_COMM_LEN];
    char filename[FILENAME_LEN];
    u32 filename_length;
    u32 filename_may_be_truncated;
};

// Sends process execution events to user space.
BPF_PERF_OUTPUT(events);

// Monitors entry into the execve system call.
TRACEPOINT_PROBE(syscalls, sys_enter_execve)
{
    struct exec_event event = {};

    u64 pid_uid = bpf_get_current_pid_tgid();
    u64 uid_gid = bpf_get_current_uid_gid();

    event.pid = pid_uid >> 32;
    event.uid = uid_gid & 0xFFFFFFFF;

    // Reject events with an invalid process ID.
    if (event.pid == 0) {
        return 0;
    }

    event.timestamp_ns = bpf_ktime_get_ns();

    // Reject events with an invalid timestamp.
    if (event.timestamp_ns == 0) {
        return 0;
    }

    bpf_get_current_comm(&event.comm, sizeof(event.comm));

    // Read the executable filename.
    int result = bpf_probe_read_user_str(
        &event.filename,
        sizeof(event.filename),
        args->filename
    );

    // Reject failed or empty filename reads.
    if (result <= 1) {
        return 0;
    }

    // Store captured filename length, excluding null.
    event.filename_length = result - 1;

    // Validate the captured filename length.
    if (event.filename_length > FILENAME_LEN - 1) {
        return 0;
    }

    // Flag filenames that fill the available buffer.
    event.filename_may_be_truncated =
        (result >= sizeof(event.filename));

    // Submit the validated event to user space.
    events.perf_submit(args, &event, sizeof(event));

    return 0;
}
