from math import gcd


def product(*args):
    result = {()}

    for arg in args:
        result = {(*prefix, item) for prefix in result for item in arg}

    return result


def lcm(a, b, *rest):
    result = a * b // gcd(a, b)

    for value in rest:
        result = result * value // gcd(result, value)

    return result


def compose(*functions):
    def composed(value):
        for function in reversed(functions):
            value = function(value)

        return value

    return composed
