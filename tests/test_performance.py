import subprocess
import time
import statistics


def measure_execution(iterations=50):
    if isinstance(iterations, bool) or not isinstance(iterations, int) or iterations <= 0:
        raise ValueError("Iterations must be a positive integer")

    timings = []

    for _ in range(iterations):
        start = time.perf_counter()

        subprocess.run(
            ["/bin/true"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        end = time.perf_counter()
        timings.append((end - start) * 1000)

    return {
        "average": statistics.mean(timings),
        "fastest": min(timings),
        "slowest": max(timings),
        "median": statistics.median(timings)
    }


if __name__ == "__main__":
    results = measure_execution()

    print("\nKernelGuard Performance Benchmark")
    print("---------------------------------")
    print("Number of executions: 50")
    print(f"Average time:  {results['average']:.4f} ms")
    print(f"Fastest time:  {results['fastest']:.4f} ms")
    print(f"Slowest time:  {results['slowest']:.4f} ms")
    print(f"Median time:   {results['median']:.4f} ms")
