import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        curr_time = time.time()
        result = func(*args, **kwargs)
        time_lapsed = time.time() - curr_time
        print(time_lapsed)
        return result
    return wrapper

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args = {args} and kwargs = {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
@timer
def greet(name, greeting = "Hello"):
    time.sleep(1)
    print(f"{greeting}! {name}")


@log_calls
def add(a, b):
    return a + b

# print(add(2, 3))
greet("Aadarsh", greeting="Hi")

