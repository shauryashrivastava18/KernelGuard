
#include <uapi/linux/ptrace.h>

#define TASK_COMM_LEN 16
#define FILENAME_LEN 256

// Structure to store process execution details
struct exec_event {
    u32 pid;
    u32 uid;
    char comm[TASK_COMM_LEN];
    char filename[FILENAME_LEN];
};

// Perf event buffer for sending data to user space
BPF_PERF_OUTPUT(events);

// Monitor execve system call
TRACEPOINT_PROBE(syscalls, sys_enter_execve)
{
    struct exec_event event = {};

    // Capture PID and UID
    u64 pid_uid = bpf_get_current_pid_tgid();
    u64 uid_gid = bpf_get_current_uid_gid();

    event.pid = pid_uid >> 32;
    event.uid = uid_gid & 0xFFFFFFFF;

    // Capture process name
    bpf_get_current_comm(&event.comm, sizeof(event.comm));

    // Capture executable filename
    bpf_probe_read_user_str(
        &event.filename,
        sizeof(event.filename),
        args->filename
    );

    // Send event to user space
    events.perf_submit(args, &event, sizeof(event));

    return 0;
}
