#!/usr/bin/env python3
"""Создать заготовку дня: python3 new_day.py <день>"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

TEMPLATE = '''"""Day {day}: https://adventofcode.com/2026/day/{day}

Кратко: TODO — опиши задачу своими словами.
"""

# Ответы на example.txt: (часть 1, часть 2). None = ещё не решена/не проверена.
EXPECTED = (None, None)


def parse(data: str):
    return data


def part1(data: str):
    raise NotImplementedError


def part2(data: str):
    raise NotImplementedError
'''


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        day = int(sys.argv[1])
    except ValueError:
        sys.exit(f"не понял день: {sys.argv[1]!r}")
    folder = ROOT / "days" / f"day{day:02d}"
    if folder.exists():
        sys.exit(f"{folder.relative_to(ROOT)} уже существует")
    folder.mkdir(parents=True)
    (folder / "input.txt").write_text("")
    (folder / "example.txt").write_text("")
    (folder / "solution.py").write_text(TEMPLATE.format(day=day))
    print(f"создано {folder.relative_to(ROOT)}: solution.py, example.txt, input.txt")
    print(f"условие: https://adventofcode.com/2026/day/{day}")


if __name__ == "__main__":
    main()
