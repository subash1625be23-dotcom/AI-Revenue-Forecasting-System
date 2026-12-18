import time
from functools import wraps

def monitor_performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_execution_seconds = time.perf_counter() - start
        return result
    wrapper.last_execution_seconds = None
    return wrapper
