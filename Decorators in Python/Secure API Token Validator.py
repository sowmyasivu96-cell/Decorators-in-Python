import functools
import datetime

# --- Token Validator Decorator ---
def validate_token(expected_token):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            token = kwargs.get("token", None)  # token must be passed as kwarg
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if token == expected_token:
                print(f"[{timestamp}] Access GRANTED -> {func.__name__}")
                return func(*args, **kwargs)
            else:
                print(f"[{timestamp}] Access DENIED -> {func.__name__} | Invalid/Missing Token")
                return None
        return wrapper
    return decorator


# --- Example API Endpoints ---
@validate_token("secret_token")
def get_user_data(user_id, **kwargs):
    return {"id": user_id, "name": "Alice", "role": "admin"}

@validate_token("secret_token")
def update_order(order_id, status, **kwargs):
    return {"order_id": order_id, "status": status, "message": "Updated successfully"}


# --- Example Usage ---
if __name__ == "__main__":
    print(get_user_data(101, token="secret_token"))   # ✅ Allowed
    print(get_user_data(102, token="wrong_token"))    # ❌ Denied
    print(update_order(5001, "shipped", token="secret_token"))  # ✅ Allowed
    print(update_order(5002, "cancelled"))            # ❌ Missing token
