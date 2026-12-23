import sys


def number_lines(source):
    for number, line in enumerate(source, start=1):
        print(f"{number:>6}\t{line.removesuffix('\n')}")


def main():
    paths = sys.argv[1:]
    if paths:
        for path in paths:
            with open(path, encoding="utf-8") as source:
                number_lines(source)
    else:
        number_lines(sys.stdin)


if __name__ == "__main__":
    main()
