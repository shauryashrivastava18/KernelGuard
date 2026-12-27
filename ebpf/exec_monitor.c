#include <uapi/linux/ptrace.h>

#define TASK_COMM_LEN 16

struct event_t {
    u32 pid;
    char comm[TASK_COMM_LEN];
    char filename[256];
};

BPF_ARRAY(target_pid, u32, 1);

BPF_PERF_OUTPUT(events);

TRACEPOINT_PROBE(syscalls, sys_enter_execve)
{
    struct bpf_pidns_info ns = {};

    if (bpf_get_ns_current_pid_tgid(
            PIDNS_DEV,
            PIDNS_INO,
            &ns,
            sizeof(ns)))
        return 0;

    u32 pid = ns.tgid;

    u32 key = 0;
    u32 *selected_pid = target_pid.lookup(&key);

    if (!selected_pid)
        return 0;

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
