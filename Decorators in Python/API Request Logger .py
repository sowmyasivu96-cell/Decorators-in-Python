import functools
import datetime
import random

# --- Decorator for Logging ---
def api_logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            result = func(*args, **kwargs)
            status = "Success"
        except Exception as e:
            result = None
            status = f"Fail ({str(e)})"
        
        print(f"[{timestamp}] Function: {func.__name__} | "
              f"Args: {args} | Kwargs: {kwargs} | Status: {status}")
        
        return result
    return wrapper


# --- Example API functions ---
@api_logger
def fetch_user(user_id):
    if random.choice([True, False]):  # Simulate success/fail
        return {"id": user_id, "name": "Alice"}
    else:
        raise ValueError("User not found")

@api_logger
def create_order(order_id, amount, **details):
    if amount <= 0:
        raise ValueError("Invalid order amount")
    return {"order_id": order_id, "amount": amount, "details": details}


# --- Test calls ---
if __name__ == "__main__":
    fetch_user(101)
    create_order(5001, 250.75, product="Laptop", qty=1)
    create_order(5002, 0, product="Phone", qty=2)
