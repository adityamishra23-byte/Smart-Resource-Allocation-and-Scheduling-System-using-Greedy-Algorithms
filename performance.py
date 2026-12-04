
import time
import psutil
import os
import tracemalloc


def measure_performance(function, *args):

    process = psutil.Process(os.getpid())

    memory_before = process.memory_info().rss / (1024 * 1024)

    tracemalloc.start()

    start_time = time.perf_counter()

    result = function(*args)

    end_time = time.perf_counter()

    current_memory, peak_memory = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    memory_after = process.memory_info().rss / (1024 * 1024)

    execution_time = (end_time - start_time) * 1000

    memory_used = peak_memory / 1024

    return {
        "result": result,
        "execution_time": execution_time,
        "memory_used": memory_used,
        "process_memory_before": memory_before,
        "process_memory_after": memory_after
    }
