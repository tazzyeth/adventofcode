import sys
from collections import defaultdict
from pathlib import Path


def read_input() -> list[str]:
    # stdin if piped/redirection, else file (default input.txt)
    if not sys.stdin.isatty():
        return sys.stdin.read().splitlines()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input.txt")
    return path.read_text(encoding="utf-8").splitlines()


def find_start(grid: list[str]) -> tuple[int, int]:
    for r, row in enumerate(grid):
        c = row.find("S")
        if c != -1:
            return r, c
    raise ValueError("No 'S' found")


def resolve_row_splitters(grid: list[str], r: int, counts: dict[int, int]) -> dict[int, int]:
    """
    If a particle is on '^' in this row, it splits to left+right on the same row.
    Keep resolving until no active position is on '^'.
    """
    W = len(grid[0])

    while True:
        # find one splitter to resolve (keeps logic very readable)
        splitter_col = None
        for c in counts:
            if 0 <= c < W and grid[r][c] == "^":
                splitter_col = c
                break

        if splitter_col is None:
            return counts  # stable

        ways = counts.pop(splitter_col)

        # branch left/right
        if splitter_col - 1 >= 0:
            counts[splitter_col - 1] = counts.get(splitter_col - 1, 0) + ways
        if splitter_col + 1 < W:
            counts[splitter_col + 1] = counts.get(splitter_col + 1, 0) + ways


def count_timelines(grid: list[str]) -> int:
    H = len(grid)
    W = max(len(row) for row in grid)
    grid = [row.ljust(W, ".") for row in grid]

    sr, sc = find_start(grid)

    # start: one particle at S, then it moves to row sr+1 same column
    counts: dict[int, int] = {sc: 1}

    for r in range(sr + 1, H):
        # resolve any splitter chain(s) on this row
        counts = resolve_row_splitters(grid, r, counts)

        # moving down just keeps the same columns; drop out-of-bounds
        counts = {c: v for c, v in counts.items() if 0 <= c < W}

        if not counts:
            break

    # particle has completed all journeys after the last processed row
    return sum(counts.values())


if __name__ == "__main__":
    grid = read_input()
    print(count_timelines(grid))
