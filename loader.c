
#include <stdio.h>
#include <bpf/libbpf.h>

int main(void)
{
    struct bpf_object *network_obj;
    struct bpf_object *file_obj;

    struct bpf_program *network_prog;
    struct bpf_program *file_prog;

    struct bpf_link *network_link;
    struct bpf_link *file_link;

    int err;

    /* Open network monitor */
    network_obj = bpf_object__open_file(
        "ebpf/network_monitor.o", NULL
    );

    if (libbpf_get_error(network_obj)) {
        fprintf(stderr, "Failed to open network monitor\n");
        return 1;
    }

    /* Open file monitor */
    file_obj = bpf_object__open_file(
        "ebpf/file_monitor.o", NULL
    );

    if (libbpf_get_error(file_obj)) {
        fprintf(stderr, "Failed to open file monitor\n");
        bpf_object__close(network_obj);
        return 1;
    }

    /* Load network monitor */
    err = bpf_object__load(network_obj);

    if (err) {
        fprintf(stderr, "Failed to load network monitor: %d\n", err);
        goto cleanup;
    }

    /* Load file monitor */
    err = bpf_object__load(file_obj);

    if (err) {
        fprintf(stderr, "Failed to load file monitor: %d\n", err);
        goto cleanup;
    }

    printf("Both monitoring programs loaded successfully!\n");

    /* Find programs */
    network_prog = bpf_object__find_program_by_name(
        network_obj, "monitor_tcp_connect"
    );

    file_prog = bpf_object__find_program_by_name(
        file_obj, "monitor_vfs_write"
    );

    if (!network_prog || !file_prog) {
        fprintf(stderr, "Failed to find monitoring programs\n");
        goto cleanup;
    }

    /* Attach network monitor */
    network_link = bpf_program__attach_kprobe(
        network_prog, false, "tcp_connect"
    );

    if (libbpf_get_error(network_link)) {
        fprintf(stderr, "Failed to attach network monitor\n");
        goto cleanup;
    }

    printf("Network monitor attached successfully!\n");

    /* Attach file monitor */
    file_link = bpf_program__attach_kprobe(
        file_prog, false, "vfs_write"
    );

    if (libbpf_get_error(file_link)) {
        fprintf(stderr, "Failed to attach file monitor\n");
        bpf_link__destroy(network_link);
        goto cleanup;
    }

    printf("File monitor attached successfully!\n");
    printf("KernelGuard is monitoring. Press Enter to stop.\n");

    getchar();

    bpf_link__destroy(file_link);
    bpf_link__destroy(network_link);

cleanup:
    bpf_object__close(file_obj);
    bpf_object__close(network_obj);

    return 0;
}

