"""Shared helpers for Advent of Code solutions: input loading and parsing."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUTS = ROOT / "inputs"


# --- Input ------------------------------------------------------------------

def input_path(year: int, day: int, example: bool = False) -> Path:
    """Local path of a day's input (or example): inputs/<year>/dayNN[_example].txt."""
    suffix = "_example" if example else ""
    return INPUTS / str(year) / f"day{day:02d}{suffix}.txt"


def puzzle_url(year: int, day: int) -> str:
    return f"https://adventofcode.com/{year}/day/{day}"


def get_input(year: int, day: int, example: bool = False) -> str:
    """Return a day's input (or example) as text, without the trailing newline.

    Inputs are pasted by hand into inputs/ (gitignored). Leading whitespace is
    kept, since it can be meaningful.
    """
    path = input_path(year, day, example)
    if not path.exists() or not path.read_text().strip():
        source = puzzle_url(year, day) + ("" if example else "/input")
        raise FileNotFoundError(
            f"Paste the {'example' if example else 'input'} from {source} "
            f"into {path.relative_to(ROOT)}"
        )
    return path.read_text().rstrip("\n")


# --- Parsing ----------------------------------------------------------------

def lines(text: str) -> list[str]:
    """Split text into lines."""
    return text.splitlines()


def ints(text: str, negative: bool = True) -> list[int]:
    """All integers in a string, in order: ints("x=3, y=-7") -> [3, -7].

    With negative=False a '-' is ignored, so ranges like "1-5" give [1, 5].
    """
    pattern = r"-?\d+" if negative else r"\d+"
    return [int(n) for n in re.findall(pattern, text)]


def grid(text: str) -> list[list[str]]:
    """Character grid as a list of rows: grid(text)[row][col]."""
    return [list(row) for row in text.splitlines()]
