import os
import re
import subprocess

SOLUTION = os.path.join("solution", "task5.py")
RESOURCES = os.path.join("test", "resources", "task5")
NUMBERS = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s*(.*)$")


def wc_stats(data: bytes):
    return data.count(b"\n"), len(data.split()), len(data)


def parse(line):
    match = NUMBERS.match(line)
    assert match, f"строка не похожа на вывод wc: {line!r}"
    return int(match.group(1)), int(match.group(2)), int(match.group(3)), match.group(4).strip()


def test_total_line_for_several_files():
    # README: при нескольких файлах в конце выводится суммарная статистика (total).
    paths = [os.path.join(RESOURCES, f"test_input_{i}.txt") for i in (1, 2, 3)]
    result = subprocess.run(["python", SOLUTION, *paths], stdout=subprocess.PIPE, check=False)
    lines = [line for line in result.stdout.decode().splitlines() if line.strip()]
    assert len(lines) == len(paths) + 1, "нужна строка на каждый файл и строка total"
    totals = [0, 0, 0]
    for path in paths:
        with open(path, "rb") as f:
            for i, value in enumerate(wc_stats(f.read())):
                totals[i] += value
    assert parse(lines[-1]) == (*totals, "total")


def test_stdin_without_files():
    # README: если файлов нет, читается весь вход и печатается статистика без имени.
    path = os.path.join(RESOURCES, "test_input_2.txt")
    with open(path, "rb") as f:
        data = f.read()
    result = subprocess.run(["python", SOLUTION], input=data, stdout=subprocess.PIPE, check=False)
    lines = [line for line in result.stdout.decode().splitlines() if line.strip()]
    assert len(lines) == 1, "без файлов нужна одна строка статистики"
    assert parse(lines[0]) == (*wc_stats(data), "")
