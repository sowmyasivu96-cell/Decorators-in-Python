import functools
import time
import datetime

# --- Retry Decorator ---
def retry(max_retries=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < max_retries:
                attempt += 1
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                try:
                    result = func(*args, **kwargs)
                    print(f"[{timestamp}] Attempt {attempt}: SUCCESS -> {func.__name__}")
                    return result
                except Exception as e:
                    print(f"[{timestamp}] Attempt {attempt}: FAIL -> {func.__name__} | Error: {e}")
                    if attempt < max_retries:
                        time.sleep(delay)
            print(f"[{timestamp}] FINAL STATUS: FAILED after {max_retries} attempts -> {func.__name__}")
            return None
        return wrapper
    return decorator


# --- Example Network Functions ---
@retry(max_retries=3, delay=2)
def unstable_network_request(url):
    import random
    if random.choice([True, False]):  # Simulate random failure
        return f"Data from {url}"
    else:
        raise ConnectionError("Network timeout")


# --- Example Usage ---
if __name__ == "__main__":
    print(unstable_network_request("https://api.example.com"))
