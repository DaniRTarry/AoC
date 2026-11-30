"""Create a day's folder from the template, plus empty input and example files.

Usage: python new_day.py DAY [--year YEAR]
"""

import argparse

from aoc_tools import ROOT, input_path, puzzle_url

TEMPLATE = '''\
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # repo root, to import aoc_tools
from aoc_tools import get_input, ints, lines, grid

YEAR, DAY = __YEAR__, __DAY__


def part1(data):
    ...


def part2(data):
    ...


if __name__ == "__main__":
    data = get_input(YEAR, DAY, example="-e" in sys.argv)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
'''


def create(path, content=""):
    """Create a file with its parent folders; never overwrite an existing one."""
    if path.exists():
        print(f"exists:  {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"created: {path.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("day", type=int)
    parser.add_argument("--year", type=int, default=2026)
    args = parser.parse_args()
    year, day = args.year, args.day
    if not 1 <= day <= 25:
        parser.error("day must be between 1 and 25")

    code = TEMPLATE.replace("__YEAR__", str(year)).replace("__DAY__", str(day))
    create(ROOT / str(year) / f"day{day:02d}" / "solution.py", code)
    create(input_path(year, day))
    create(input_path(year, day, example=True))
    print(f"puzzle:  {puzzle_url(year, day)}")


if __name__ == "__main__":
    main()
