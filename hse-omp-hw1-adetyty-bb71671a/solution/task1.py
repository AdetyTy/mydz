def remove_adjacent(xs):
    result = []
    for x in xs:
        if not result or result[-1] != x:
            result.append(x)
    return result


def linear_merge(xs, ys):
    result = []
    i = 0
    j = 0
    while i < len(xs) and j < len(ys):
        if xs[i] <= ys[j]:
            result.append(xs[i])
            i += 1
        else:
            result.append(ys[j])
            j += 1
    result.extend(xs[i:])
    result.extend(ys[j:])
    return result


def is_correct(brackets):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for bracket in brackets:
        if bracket in "([{":
            stack.append(bracket)
        elif bracket in pairs:
            if not stack or stack.pop() != pairs[bracket]:
                return False
        else:
            return False
    return not stack
