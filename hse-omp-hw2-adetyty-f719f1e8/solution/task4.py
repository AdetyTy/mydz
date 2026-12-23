import functools


def retry(exc_cls, *, max_attempt):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempt + 1):
                try:
                    return func(*args, **kwargs)
                except exc_cls:
                    if attempt == max_attempt:
                        raise

        return wrapper

    return decorator
