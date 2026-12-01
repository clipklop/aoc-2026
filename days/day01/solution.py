"""Day 1: Dusty Shed — https://adventofcode.com/2026/day/1

Часть 1: в списке ID контейнеров найти три самых частых ID
и перемножить сами ID (не частоты).
Часть 2: скрыта до сабмита части 1.
"""

from collections import Counter

EXPECTED = (186276, None)


def parse(data: str) -> list[int]:
    return [int(x) for x in data.split()]


def part1(data: str) -> int:
    counts = Counter(parse(data))
    # перемножаем сами ID трёх самых частых; при равных частотах порядок
    # берём как у Counter.most_common (порядок первого появления)
    top3 = [item for item, _ in counts.most_common(3)]
    return top3[0] * top3[1] * top3[2]


def part2(data: str):
    raise NotImplementedError
