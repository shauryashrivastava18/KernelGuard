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

    // Capture timestamp in nanoseconds.
    event.timestamp_ns = bpf_ktime_get_ns();

    bpf_get_current_comm(&event.comm, sizeof(event.comm));

    bpf_probe_read_user_str(
        &event.filename,
        sizeof(event.filename),
        args->filename
    );

    events.perf_submit(args, &event, sizeof(event));

    return 0;
}
