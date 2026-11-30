# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) in Python.

> This repo only contains my code. Puzzle text and inputs are not included,
> as [the author asks](https://adventofcode.com/2026/about) that they not be redistributed.

## Structure

```
2026/
  day01/solution.py
  day02/solution.py
  ...
aoc_tools.py  # helpers: read input, ints(), grid()...
new_day.py    # creates a day's folder from the template
inputs/       # inputs and examples (gitignored, local only)
```

## Usage

```bash
python new_day.py 1                  # creates 2026/day01 and empty input files
python 2026/day01/solution.py -e     # run on the example
python 2026/day01/solution.py        # run on the real input
```

Paste your input into `inputs/2026/day01.txt` and the example into
`inputs/2026/day01_example.txt`.

## Progress

| Year | Days |
|------|------|
| 2026 | 0/12 |
