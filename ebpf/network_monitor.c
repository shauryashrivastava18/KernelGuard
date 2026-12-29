#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>

#define TARGET_PID 1286

SEC("kprobe/tcp_connect")
int monitor_tcp_connect(struct pt_regs *ctx)
{
    __u32 pid = bpf_get_current_pid_tgid() >> 32;

    // Filter by target PID
    if (TARGET_PID != 0 && pid != TARGET_PID)
    {
        return 0;
    }

    bpf_printk(
        "KernelGuard: TCP connection attempt, PID=%d",
        pid
    );

    return 0;
}

char LICENSE[] SEC("license") = "GPL";
