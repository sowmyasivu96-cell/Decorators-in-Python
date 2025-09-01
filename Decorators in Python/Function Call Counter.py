import functools

# --- Call Counter Decorator ---
def call_counter(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"Function '{func.__name__}' called {wrapper.calls} time(s).")
        return func(*args, **kwargs)
    
    wrapper.calls = 0  # initialize call count

    # Add reset functionality
    def reset():
        wrapper.calls = 0
        print(f"Call count for '{func.__name__}' reset to 0.")
    wrapper.reset = reset

    return wrapper


# --- Example Functions ---
@call_counter
def greet(name):
    return f"Hello, {name}!"

@call_counter
def add(a, b):
    return a + b


# --- Example Usage ---
if __name__ == "__main__":
    print(greet("Alice"))
    print(greet("Bob"))
    print(add(5, 3))
    print(add(2, 7))

    # Reset call count for greet
    greet.reset()
    print(greet("Charlie"))
