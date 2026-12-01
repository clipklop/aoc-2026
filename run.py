#!/usr/bin/env python3
"""Запуск решений AoC 2026.

python3 run.py <день>            — решить день на input.txt
python3 run.py <день> --example  — решить на example.txt (с проверкой по EXPECTED)
python3 run.py --check           — проверить все дни по EXPECTED (то же делает CI)
"""
import importlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def day_folder(day: int) -> Path:
    return ROOT / "days" / f"day{day:02d}"


def load_solution(day: int):
    folder = day_folder(day)
    if not folder.exists():
        sys.exit(f"{folder.relative_to(ROOT)} не существует — создай: python3 new_day.py {day}")
    return importlib.import_module(f"days.day{day:02d}.solution")


def run_part(mod, data: str, name: str):
    """Возвращает (результат | None, skip-флаг, время в мс)."""
    fn = getattr(mod, name)
    t0 = time.perf_counter()
    try:
        result = fn(data)
    except NotImplementedError:
        return None, True, 0.0
    return result, False, (time.perf_counter() - t0) * 1000


def solve_day(day: int, example: bool) -> int:
    mod = load_solution(day)
    fname = "example.txt" if example else "input.txt"
    path = day_folder(day) / fname
    if not path.exists() or not path.read_text().strip():
        sys.exit(
            f"{path} пуст.\n"
            f"  для личного ввода:  export AOC_SESSION=... && python3 fetch_input.py {day}\n"
            f"  или вставь данные вручную"
        )
    data = path.read_text()
    label = "пример" if example else "ввод"
    print(f"== День {day:02d} ({label}, {len(data)} байт) ==")
    status = 0
    expected = getattr(mod, "EXPECTED", None) or (None, None)
    for i, part in enumerate(("part1", "part2")):
        result, skipped, ms = run_part(mod, data, part)
        if skipped:
            print(f"{part}: не решена")
            continue
        mark = ""
        if example and expected[i] is not None:
            if result == expected[i]:
                mark = " ✅"
            else:
                mark = f"  ❌ ожидалось {expected[i]}"
                status = 1
        print(f"{part}: {result}  ({ms:.1f} мс){mark}")
    return status


def check_all() -> int:
    status = 0
    folders = sorted((ROOT / "days").glob("day*"))
    if not folders:
        print("нет дней — создай первый: python3 new_day.py 1")
        return 0
    for folder in folders:
        day = int(folder.name.lstrip("day"))
        mod = load_solution(day)
        expected = getattr(mod, "EXPECTED", None) or (None, None)
        ex_path = folder / "example.txt"
        if not ex_path.exists() or not ex_path.read_text().strip():
            continue
        data = ex_path.read_text()
        for i, part in enumerate(("part1", "part2")):
            want = expected[i] if i < len(expected) else None
            if want is None:
                continue
            result, skipped, _ = run_part(mod, data, part)
            if skipped:
                status = 1
                print(f"день {day:02d} {part}: EXPECTED задан ({want}), но решение не реализовано ❌")
            elif result == want:
                print(f"день {day:02d} {part}: {result} ✅")
            else:
                status = 1
                print(f"день {day:02d} {part}: получено {result}, ожидалось {want} ❌")
    return status


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--check":
        sys.exit(check_all())
    try:
        day = int(args[0])
    except ValueError:
        sys.exit(f"не понял день: {args[0]!r}")
    sys.exit(solve_day(day, "--example" in args))


if __name__ == "__main__":
    main()
