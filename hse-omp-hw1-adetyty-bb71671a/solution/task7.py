import sys

TAIL_LINES = 17


def write_lines(lines):
    for line in lines:
        sys.stdout.write(line)
    if lines and not lines[-1].endswith("\n"):
        sys.stdout.write("\n")


def last_lines(source):
    return source.readlines()[-TAIL_LINES:]


def main():
    paths = sys.argv[1:]
    if not paths:
        write_lines(last_lines(sys.stdin))
        return
    multiple = len(paths) > 1
    for index, path in enumerate(paths):
        if multiple:
            if index:
                print()
            print(f"==> {path} <==")
        with open(path, encoding="utf-8") as source:
            write_lines(last_lines(source))


if __name__ == "__main__":
    main()
