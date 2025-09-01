import functools

# --- Caching Decorator ---
def memoize(func):
    cache = {}  # Dictionary for caching results
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Build a cache key from args + kwargs
        key = (args, frozenset(kwargs.items()))
        
        if key in cache:
            print(f"Cache HIT for {func.__name__}{args}{kwargs}")
            return cache[key]
        else:
            print(f"Cache MISS for {func.__name__}{args}{kwargs}")
            result = func(*args, **kwargs)
            cache[key] = result
            return result
    
    return wrapper


# --- Example Functions ---
@memoize
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

@memoize
def multiply(a, b):
    return a * b


# --- Example Usage ---
if __name__ == "__main__":
    print(multiply(5, 3))   # First time → MISS
    print(multiply(5, 3))   # Second time → HIT

    print(fibonacci(10))    # First time computes
    print(fibonacci(10))    # Next time → HIT
