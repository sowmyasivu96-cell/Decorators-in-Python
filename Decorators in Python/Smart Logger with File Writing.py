import functools
import datetime

# --- Smart Logger Decorator ---
def smart_logger(level="INFO"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                result = func(*args, **kwargs)
                log_message = f"[{timestamp}] [{level}] Function: {func.__name__} | Result: {result}\n"
            except Exception as e:
                result = None
                log_message = f"[{timestamp}] [ERROR] Function: {func.__name__} | Error: {e}\n"

            # Write to log.txt
            with open("log.txt", "a") as f:
                f.write(log_message)

            return result
        return wrapper
    return decorator


# --- Example Functions ---
@smart_logger(level="DEBUG")
def add(a, b):
    return a + b

@smart_logger(level="INFO")
def greet(name):
    return f"Hello, {name}!"

@smart_logger(level="WARNING")
def divide(a, b):
    return a / b


# --- Example Usage ---
if __name__ == "__main__":
    print(add(5, 3))
    print(greet("Alice"))
    print(divide(10, 2))
    print(divide(5, 0))   # Will log error
