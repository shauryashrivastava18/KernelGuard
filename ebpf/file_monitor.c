#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_tracing.h>

SEC("kprobe/vfs_write")
int monitor_vfs_write(struct pt_regs *ctx)
{
    __u32 pid = bpf_get_current_pid_tgid() >> 32;

    bpf_printk(
        "KernelGuard: File write detected, PID=%d",
        pid
    );

    return 0;
}

char LICENSE[] SEC("license") = "GPL";
