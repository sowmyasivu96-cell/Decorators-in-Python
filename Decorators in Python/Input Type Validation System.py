import functools
import inspect

# --- Type Validation Decorator ---
def type_check(*expected_types):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Bind args to parameter names for matching
            sig = inspect.signature(func)
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()

            for (arg_name, value), expected in zip(bound.arguments.items(), expected_types):
                if not isinstance(value, expected):
                    raise TypeError(
                        f"Argument '{arg_name}' must be {expected.__name__}, "
                        f"but got {type(value).__name__}"
                    )
            
            return func(*args, **kwargs)
        return wrapper
    return decorator


# --- Example Functions ---
@type_check(int, int)
def add(a, b):
    return a + b

@type_check(str, str)
def concat(s1, s2):
    return s1 + s2

@type_check(list, int)
def repeat_list(lst, times):
    return lst * times


# --- Example Usage ---
if __name__ == "__main__":
    print(add(5, 3))              # ✅ Works
    print(concat("Hello, ", "World!"))  # ✅ Works
    print(repeat_list([1, 2], 3)) # ✅ Works
    # print(add(5, "oops"))       # ❌ Raises TypeError
