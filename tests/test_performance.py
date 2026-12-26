import subprocess
import time
import statistics
import threading
import contextlib
import os

from monitor import ProcessMonitor


def measure_execution(iterations=50):
    timings = []

    for _ in range(iterations):
        start = time.perf_counter()

        subprocess.run(
            ["/bin/true"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        elapsed = (time.perf_counter() - start) * 1000
        timings.append(elapsed)

    return {
        "average": statistics.mean(timings),
        "median": statistics.median(timings),
        "fastest": min(timings),
        "slowest": max(timings),
    }


def main():
    iterations = 50

    print("Measuring WITHOUT KernelGuard...")
    baseline = measure_execution(iterations)

    print("\nStarting KernelGuard monitoring...")

    monitor = ProcessMonitor()

    monitor_thread = threading.Thread(
        target=monitor.start,
        daemon=True,
    )

    monitor_thread.start()

    try:
        time.sleep(1)

        if not monitor.running:
            raise RuntimeError("KernelGuard failed to start")

        print("Measuring WITH KernelGuard...")

        with open(os.devnull, "w") as null_output:
            with contextlib.redirect_stdout(null_output):
                monitored = measure_execution(iterations)

    finally:
        monitor.stop()
        monitor_thread.join(timeout=3)

    overhead = monitored["average"] - baseline["average"]

    print("\n========== KernelGuard Performance ==========")
    print(f"Executions:          {iterations}")
    print(f"Without monitoring:  {baseline['average']:.4f} ms")
    print(f"With monitoring:     {monitored['average']:.4f} ms")
    print(f"Additional overhead: {overhead:.4f} ms")
    print(f"Events captured:     {len(monitor.events)}")
    print("=============================================")


if __name__ == "__main__":
    main()
