def _make_fib(index, value, previous):
    def fib():
        globals()[f"fib{index + 1}"] = _make_fib(index + 1, value + previous, value)
        return value

    return fib


def fib1():
    return 1


def fib2():
    return 1


def fib3():
    globals()["fib4"] = _make_fib(4, 3, 2)
    return 2
