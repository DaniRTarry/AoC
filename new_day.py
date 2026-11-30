"""Create a day's notebook from the template, plus empty input and example files.

Usage: python new_day.py DAY [--year YEAR]
"""

import argparse
import json
from datetime import date

from aoc_tools import ROOT, input_path, puzzle_url

SETUP = """\
import sys
from pathlib import Path

# Repo root (first parent folder with aoc_tools.py), to import aoc_tools
root = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "aoc_tools.py").exists())
sys.path.insert(0, str(root))
from aoc_tools import get_input, ints, lines, grid"""

LOAD = """\
YEAR, DAY = __YEAR__, __DAY__
EXAMPLE = True  # False for the real input

data = get_input(YEAR, DAY, example=EXAMPLE)"""

PART = """\
def part__N__(data):
    ...


part__N__(data)"""

ANSWERS = """\
## Answers

- Part 1:
- Part 2:"""


def cell(kind, text):
    """Notebook cell; source is stored as a list of lines, as Jupyter does."""
    c = {"cell_type": kind, "metadata": {}, "source": text.splitlines(keepends=True)}
    if kind == "code":
        c.update(execution_count=None, outputs=[])
    return c


def notebook(year, day):
    title = f"# {year} - Day {day}\n\n[Puzzle]({puzzle_url(year, day)})"
    load = LOAD.replace("__YEAR__", str(year)).replace("__DAY__", str(day))
    cells = [
        cell("markdown", title),
        cell("code", SETUP),
        cell("code", load),
        cell("markdown", "## Part 1"),
        cell("code", PART.replace("__N__", "1")),
        cell("markdown", "## Part 2"),
        cell("code", PART.replace("__N__", "2")),
        cell("markdown", ANSWERS),
    ]
    meta = {"language_info": {"name": "python"}}
    return {"cells": cells, "metadata": meta, "nbformat": 4, "nbformat_minor": 4}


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
    parser.add_argument("--year", type=int, default=date.today().year,
                        help="default: current year")
    args = parser.parse_args()
    year, day = args.year, args.day
    if not 1 <= day <= 25:
        parser.error("day must be between 1 and 25")

    nb = json.dumps(notebook(year, day), indent=1, ensure_ascii=False) + "\n"
    create(ROOT / str(year) / f"day{day:02d}" / f"{year}_day{day:02d}.ipynb", nb)
    create(input_path(year, day))
    create(input_path(year, day, example=True))
    print(f"puzzle:  {puzzle_url(year, day)}")


if __name__ == "__main__":
    main()
