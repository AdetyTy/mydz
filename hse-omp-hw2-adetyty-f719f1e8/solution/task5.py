import functools
import time


def calmer(func=None, *, max_rate=1):
    def decorator(function):
        last_call = 0.0

        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            nonlocal last_call

            now = time.monotonic()
            wait = 1 / max_rate - (now - last_call)

            if wait > 0:
                time.sleep(wait)

            last_call = time.monotonic()
            return function(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator

    return decorator(func)
