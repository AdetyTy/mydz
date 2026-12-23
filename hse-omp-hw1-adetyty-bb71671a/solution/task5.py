import sys


def count_stats(data):
    return data.count(b"\n"), len(data.split()), len(data)


def format_line(lines, words, bytes_count, name, widths):
    parts = [
        str(lines).rjust(widths[0]),
        str(words).rjust(widths[1]),
        str(bytes_count).rjust(widths[2]),
    ]
    line = " ".join(parts)
    if name:
        line = f"{line} {name}"
    return line


def main():
    paths = sys.argv[1:]
    if not paths:
        stats = [count_stats(sys.stdin.buffer.read())]
        names = [""]
    else:
        stats = []
        for path in paths:
            with open(path, "rb") as source:
                stats.append(count_stats(source.read()))
        names = list(paths)
        if len(paths) > 1:
            total = tuple(sum(value[i] for value in stats) for i in range(3))
            stats.append(total)
            names.append("total")
    widths = [max(len(str(value[i])) for value in stats) for i in range(3)]
    for (lines, words, bytes_count), name in zip(stats, names):
        print(format_line(lines, words, bytes_count, name, widths))


if __name__ == "__main__":
    main()
