import os
import subprocess

SOLUTION = os.path.join("solution", "task7.py")
RESOURCES = os.path.join("test", "resources", "task7")
TAIL_N = 17


def test_stdin_without_files():
    # README: если файлов нет, выводятся последние 17 строк stdin.
    path = os.path.join(RESOURCES, "stdin_input.txt")
    with open(path, encoding="utf-8") as f:
        data = f.read()
    result = subprocess.run(["python", SOLUTION], input=data, stdout=subprocess.PIPE, text=True, check=False)
    expected = "".join(data.splitlines(keepends=True)[-TAIL_N:])
    assert result.stdout.rstrip("\n") == expected.rstrip("\n")
