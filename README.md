# Advent of Code 2026 ⭐

![examples](https://github.com/clipklop/aoc-2026/actions/workflows/examples.yml/badge.svg)

Решения [Advent of Code 2026](https://adventofcode.com/2026). Чистый Python 3, без зависимостей — только стандартная библиотека.

## Структура

```
days/day01/
├── solution.py   # parse / part1 / part2 + EXPECTED (ответы на примере)
├── example.txt   # пример из условия
└── input.txt     # личный ввод — в git не попадает
run.py            # запуск решений и проверка по примерам
new_day.py        # создать заготовку нового дня
fetch_input.py    # скачать личный ввод с adventofcode.com
.github/workflows/ci.yml  # CI: проверка всех дней на примерах
```

## Настройка сессии

Ввод у каждого игрока свой и отдаётся по cookie-сессии:

1. Залогинься на https://adventofcode.com/2026
2. DevTools → Application → Cookies → скопируй значение `session`
3. `export AOC_SESSION=...` — удобно добавить в `~/.zshrc`

Не коммить сессию и не публикуй её.

## Команды

```bash
python3 new_day.py 2        # создать days/day02 из шаблона
python3 fetch_input.py 2    # скачать days/day02/input.txt (нужен AOC_SESSION)
python3 run.py 2            # решить день на input.txt
python3 run.py 2 --example  # решить на example.txt (с проверкой по EXPECTED)
python3 run.py --check      # проверить все дни по EXPECTED — это же делает CI
```

Ритм: вписал `EXPECTED`, положил `example.txt` — CI и `run.py --check` держат решения в узде. Часть 2 почти всегда переворачивает условие части 1 — переписывать нормально.

## Этикет AoC

- `input.txt` персональный и лицензирован только тебе — не публикуй его (уже в .gitignore).
- Текст части 2 открывается только после сабмита части 1 — не спойлерь его публично раньше времени.
- Ввод не меняется, поэтому `fetch_input.py` не перезапрашивает сервер, пока файл заполнен (форс — `--force`).

## Прогресс

| День | Часть 1 | Часть 2 |
|---|---|---|
| 1 | ⭐ | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |
| 11 | | |
| 12 | | |
| 13 | | |
| 14 | | |
| 15 | | |
| 16 | | |
| 17 | | |
| 18 | | |
| 19 | | |
| 20 | | |
| 21 | | |
| 22 | | |
| 23 | | |
| 24 | | |
| 25 | | |
