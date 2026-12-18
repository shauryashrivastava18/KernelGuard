#include <uapi/linux/ptrace.h>

#define TASK_COMM_LEN 16

struct event_t {
    u32 pid;
    char comm[TASK_COMM_LEN];
    char filename[256];
};

/* Stores the PID selected by Python */
BPF_ARRAY(target_pid, u32, 1);

/* Sends events to Python */
BPF_PERF_OUTPUT(events);

TRACEPOINT_PROBE(syscalls, sys_enter_execve)
{
    u64 id = bpf_get_current_pid_tgid();

    u32 pid = id >> 32;

    /* Read selected PID from BPF map */
    u32 key = 0;
    u32 *selected_pid = target_pid.lookup(&key);

    if (!selected_pid)
        return 0;

    /* PID 0 means monitor all processes */
    if (*selected_pid != 0 && *selected_pid != pid)
        return 0;

    struct event_t event = {};

    event.pid = pid;

    bpf_get_current_comm(&event.comm, sizeof(event.comm));

    bpf_probe_read_user_str(
        &event.filename,
        sizeof(event.filename),
        args->filename
    );

    events.perf_submit(args, &event, sizeof(event));

    return 0;
}
