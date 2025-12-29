"""lines = read all lines (keep spaces)
pad all lines to same width

# Step 1: find the "gap" columns (blank in every row)
gap_cols = []
for col in 0..width-1:
    if every row has a space at (row, col):
        gap_cols.add(col)

# Step 2: turn gaps into problem blocks (continuous non-gap column ranges)
blocks = []
col = 0
while col < width:
    while col < width and col in gap_cols:      # skip gaps
        col += 1
    if col == width: break

    start = col
    while col < width and col not in gap_cols:  # consume a block
        col += 1
    end = col - 1

    blocks.append([start, end])

# Step 3: solve each block and add to grand total
grand_total = 0
for each [start, end] in blocks:
    op = the '+' or '*' character found in bottom row slice [start..end]

    nums = []
    for each row above the bottom row:
        text = slice that row to [start..end], strip spaces
        if text not empty:
            nums.append(int(text))

    if op == '+': answer = sum(nums)
    if op == '*': answer = product(nums)

    grand_total += answer
"""



from functools import reduce
from operator import mul


def product(nums: list[int]) -> int:
    return reduce(mul, nums, 1)


def pad_lines(lines: list[str]) -> list[str]:
    width = max(len(line) for line in lines)
    return [line.ljust(width) for line in lines]


def find_gap_columns(lines: list[str]) -> list[bool]:
    """
    gap[col] == True if EVERY row has a space at that column.
    Those columns separate problems.
    """
    h = len(lines)
    w = len(lines[0])
    gap = []
    for col in range(w):
        gap.append(all(lines[row][col] == " " for row in range(h)))
    return gap


def split_into_blocks(gap: list[bool]) -> list[tuple[int, int]]:
    """
    Convert gap columns into continuous [start..end] blocks of non-gap columns.
    Each block is one problem.
    """
    blocks = []
    w = len(gap)
    col = 0

    while col < w:
        # skip gap columns
        while col < w and gap[col]:
            col += 1
        if col >= w:
            break

        start = col
        # consume non-gap columns
        while col < w and not gap[col]:
            col += 1
        end = col - 1

        blocks.append((start, end))

    return blocks


def solve_block(lines: list[str], block: tuple[int, int]) -> int:
    """
    Read numbers in the block (all rows except the last) and apply the operator
    from the last row.
    """
    start, end = block
    bottom = lines[-1][start : end + 1]

    if "+" in bottom:
        op = "+"
    elif "*" in bottom:
        op = "*"
    else:
        raise ValueError(f"No operator found in block slice: {bottom!r}")

    nums = []
    for row in lines[:-1]:
        token = row[start : end + 1].strip()
        if token:
            nums.append(int(token))

    return sum(nums) if op == "+" else product(nums)


def solve(text: str) -> int:
    lines = text.splitlines()
    if not lines:
        return 0

    lines = pad_lines(lines)
    gap = find_gap_columns(lines)
    blocks = split_into_blocks(gap)

    total = 0
    for block in blocks:
        total += solve_block(lines, block)

    return total


if __name__ == "__main__":
    # Expect input exactly as in the puzzle (spaces preserved).
    # Typical usage:
    #   python day6.py < input.txt
    import sys

    data = sys.stdin.read()
    print(solve(data))
