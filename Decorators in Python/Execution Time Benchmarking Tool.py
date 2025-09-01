import functools
import time
import datetime

# --- Time Benchmarking Decorator ---
def timeit(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        duration = end_time - start_time
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Function: {func.__name__} | Duration: {duration:.6f} seconds")
        return result
    return wrapper


# --- Example Functions ---
@timeit
def slow_function():
    time.sleep(2)
    return "Done with slow function"

@timeit
def fast_function():
    sum([i for i in range(10000)])  # Quick computation
    return "Done with fast function"


# --- Example Usage ---
if __name__ == "__main__":
    print(slow_function())
    print(fast_function())
