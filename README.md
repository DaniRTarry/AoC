# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) in Python.

> This repo only contains my code. Puzzle text and inputs are not included,
> as [the author asks](https://adventofcode.com/2026/about) that they not be redistributed.

## Structure

```
2026/
  day01/2026_day01.ipynb
  day02/2026_day02.ipynb
  ...
aoc_tools.py  # helpers: read input, ints(), grid()...
new_day.py    # creates a day's notebook from the template
inputs/       # inputs and examples (gitignored, local only)
```

## Usage

```bash
python new_day.py 1                  # creates 2026/day01/2026_day01.ipynb and empty input files
```

Paste your input into `inputs/2026/day01.txt` and the example into
`inputs/2026/day01_example.txt`. In the notebook, `EXAMPLE = True` runs on the
example and `EXAMPLE = False` on the real input.

`new_day.py` uses the current year by default. For another year, pass `--year`:

```bash
python new_day.py 5 --year 2023      # creates 2023/day05
```

### Setup

Solutions only use the standard library; the notebooks need a kernel with
`ipykernel`. Outputs are stripped on commit with
[nbstripout](https://github.com/kynan/nbstripout), so no input data ends up in
the repo; answers go in the notebook's last markdown cell. Once per clone:

```bash
conda create -n aoc -c conda-forge python=3.13 ipykernel nbstripout
conda activate aoc
nbstripout --install
```

## Progress

| Year | Days |
| ---- | ---- |
| 2026 | 0/12 |
