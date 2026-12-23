import os
import re
import subprocess

import pytest

SOLUTION = os.path.join("solution", "task6.py")
RESOURCES = os.path.join("test", "resources", "task6")
NUMBERED = re.compile(r"^\s*(\d+)\s(.*)$")


def check_numbered(output: str, source: str):
    # Как nl -b a: нумеруются все строки, включая пустые, с 1 по порядку.
    expected = source.splitlines()
    got = output.splitlines()
    assert len(got) == len(expected), f"строк на выходе {len(got)}, во входе {len(expected)}"
    for i, (line, src) in enumerate(zip(got, expected), start=1):
        match = NUMBERED.match(line)
        assert match, f"строка {i} без номера: {line!r}"
        assert int(match.group(1)) == i
        assert match.group(2).lstrip("\t ") == src.lstrip("\t ")


@pytest.mark.parametrize("name", ["test_input_1.txt", "test_input_2.txt"])
def test_numbers_every_line(name):
    path = os.path.join(RESOURCES, name)
    result = subprocess.run(["python", SOLUTION, path], stdout=subprocess.PIPE, text=True, check=False)
    with open(path, encoding="utf-8") as f:
        check_numbered(result.stdout, f.read())


def test_stdin_without_file():
    # README: если файл не передан, строки читаются из stdin.
    path = os.path.join(RESOURCES, "test_input_1.txt")
    with open(path, encoding="utf-8") as f:
        data = f.read()
    result = subprocess.run(["python", SOLUTION], input=data, stdout=subprocess.PIPE, text=True, check=False)
    check_numbered(result.stdout, data)
