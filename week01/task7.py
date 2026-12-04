import random

def retry(func):
    def wrapper(*args, **kwargs):
        last_error = None
        for attempt in range(1,4):
            try:
                return func(*args, **kwargs)
            except ConnectionError as e:
                last_error = e
                print(f"Attempt {attempt} failed: API timeout")
        raise last_error
    return wrapper

@retry
def flaky_api_call():
    if random.random() < 0.7:
        raise ConnectionError("API timeout")
    return "Success!"

try:
    print(flaky_api_call())
except ConnectionError as e:
    print(f"All attempts failed: {e}")