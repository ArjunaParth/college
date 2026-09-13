import time
from functools import wraps

def time_it(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[{func.__name__}] executed in {elapsed:.6f} seconds")
        return result
    return wrapper

@time_it
def compute_squares(n: int) -> list:
    return [i**2 for i in range(n)]

if __name__ == "__main__":
    compute_squares(1_000_000)
