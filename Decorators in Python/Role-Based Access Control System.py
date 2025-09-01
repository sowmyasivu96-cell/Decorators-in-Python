import functools
import datetime

# --- Access Control Decorator ---
def access_control(required_role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user, *args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if user.get("role") == required_role:
                print(f"[{timestamp}] Access GRANTED for {user['name']} "
                      f"({user['role']}) -> {func.__name__}")
                return func(user, *args, **kwargs)
            else:
                print(f"[{timestamp}] Access DENIED for {user['name']} "
                      f"({user['role']}) -> {func.__name__}")
                return None
        return wrapper
    return decorator


# --- Example Protected Functions ---
@access_control("admin")
def delete_user(user, user_id):
    print(f"User {user_id} deleted by {user['name']}")

@access_control("manager")
def view_reports(user):
    print(f"Manager {user['name']} is viewing reports.")

@access_control("employee")
def update_task(user, task_id):
    print(f"Employee {user['name']} updated task {task_id}")


# --- Example Usage ---
if __name__ == "__main__":
    admin = {"name": "Alice", "role": "admin"}
    manager = {"name": "Bob", "role": "manager"}
    employee = {"name": "Charlie", "role": "employee"}

    delete_user(admin, 101)         # Allowed ✅
    delete_user(employee, 102)      # Denied ❌
    view_reports(manager)           # Allowed ✅
    view_reports(admin)             # Denied ❌
    update_task(employee, "T-500")  # Allowed ✅
