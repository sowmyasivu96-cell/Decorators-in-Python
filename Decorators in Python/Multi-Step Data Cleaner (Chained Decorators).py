import functools

# --- Decorators ---
def remove_nulls(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x for x in data if x is not None]
        return func(cleaned)
    return wrapper

def strip_whitespace(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x.strip() if isinstance(x, str) else x for x in data]
        return func(cleaned)
    return wrapper

def to_lowercase(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x.lower() if isinstance(x, str) else x for x in data]
        return func(cleaned)
    return wrapper


# --- Final Function with Chained Decorators ---
@remove_nulls
@strip_whitespace
@to_lowercase
def preprocess(data):
    return data


# --- Example Usage ---
if __name__ == "__main__":
    raw_data = ["  Alice  ", None, "  BOB", " Charlie ", None, "DAVE  "]
    print("Raw Data:", raw_data)
    print("Cleaned Data:", preprocess(raw_data))
