"""lines = read all lines (keep spaces)
pad all lines to same width

gap_cols = columns that are spaces in EVERY row
blocks  = contiguous non-gap column ranges

grand_total = 0
for each block [start..end]:
    op = '+' or '*' found in bottom row slice [start..end]

    nums = []
    for col from end down to start:          # RIGHT to LEFT
        digits = ""
        for row from 0 to H-2:              # top to row above operator
            ch = lines[row][col]
            if ch is a digit:
                digits += ch
        if digits not empty:
            nums.append(int(digits))

    answer = sum(nums) if op == '+' else product(nums)
    grand_total += answer"""


from functools import reduce
from operator import mul
import sys
from pathlib import Path


def product(nums: list[int]) -> int:
    return reduce(mul, nums, 1)


def pad_lines(lines: list[str]) -> list[str]:
    w = max(len(s) for s in lines)
    return [s.ljust(w) for s in lines]


def find_gap_columns(lines: list[str]) -> list[bool]:
    h = len(lines)
    w = len(lines[0])
    return [all(lines[r][c] == " " for r in range(h)) for c in range(w)]


def split_into_blocks(gap: list[bool]) -> list[tuple[int, int]]:
    blocks = []
    w = len(gap)
    c = 0
    while c < w:
        while c < w and gap[c]:
            c += 1
        if c >= w:
            break
        start = c
        while c < w and not gap[c]:
            c += 1
        end = c - 1
        blocks.append((start, end))
    return blocks


def find_op(lines: list[str], start: int, end: int) -> str:
    bottom = lines[-1][start : end + 1]
    if "+" in bottom:
        return "+"
    if "*" in bottom:
        return "*"
    raise ValueError("No operator found in block")


def solve_block_part2(lines: list[str], start: int, end: int) -> int:
    op = find_op(lines, start, end)

    nums: list[int] = []
    h = len(lines)

    # read columns RIGHT -> LEFT
    for col in range(end, start - 1, -1):
        digits = []
        for row in range(0, h - 1):  # exclude bottom operator row
            ch = lines[row][col]
            if ch.isdigit():
                digits.append(ch)

        if digits:
            nums.append(int("".join(digits)))

    return sum(nums) if op == "+" else product(nums)


def solve_part2(text: str) -> int:
    lines = text.splitlines()
    if not lines:
        return 0

    lines = pad_lines(lines)
    gap = find_gap_columns(lines)
    blocks = split_into_blocks(gap)

    total = 0
    for start, end in blocks:
        total += solve_block_part2(lines, start, end)
    return total


def read_input() -> str:
    # stdin if piped/redirection, else file (default input.txt)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input.txt")
    return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    print(solve_part2(read_input()))
