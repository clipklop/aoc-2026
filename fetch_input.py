#!/usr/bin/env python3
"""Скачать личный ввод: python3 fetch_input.py <день> [--force]

Нужна переменная окружения AOC_SESSION — значение cookie `session`
со https://adventofcode.com/2026 (DevTools → Application → Cookies).

Ввод не меняется, поэтому скрипт не перезапрашивает сервер, если файл
уже заполнен; --force перезаписывает.
"""
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEAR = 2026
# AoC просит вежливо идентифицировать себя в User-Agent
USER_AGENT = "aoc-2026 personal solutions repo (github.com/clipklop/aoc-2026)"


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    try:
        day = int(args[0])
    except ValueError:
        sys.exit(f"не понял день: {args[0]!r}")
    dest = ROOT / "days" / f"day{day:02d}" / "input.txt"
    if dest.exists() and dest.read_text().strip() and "--force" not in args:
        print(f"{dest} уже заполнен — пропускаю (--force чтобы перезаписать)")
        return
    session = os.environ.get("AOC_SESSION", "")
    if not session:
        sys.exit(
            "AOC_SESSION не задан.\n"
            "Возьми значение cookie `session` со https://adventofcode.com/2026\n"
            "(DevTools → Application → Cookies) и сделай export AOC_SESSION=..."
        )
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            body = resp.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.reason} — скорее всего сессия протухла, обнови AOC_SESSION")
    if not body.strip() or "Log In" in body:
        sys.exit("сервер вернул не ввод — проверь AOC_SESSION")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body)
    print(f"ok: {dest} ({len(body)} байт)")


if __name__ == "__main__":
    main()
