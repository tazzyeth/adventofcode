import sys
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


def count_splits(grid: list[str]) -> int:
    H = len(grid)
    W = len(grid[0]) if H else 0

    sr, sc = find_start(grid)

    # active beam columns at current row
    active = {sc}
    splits = 0

    # start from the row below S (beam moves downward)
    for r in range(sr + 1, H):
        if not active:
            break

        # Step 1: keep resolving splits ON THIS ROW
        # until no active beam is sitting on a splitter '^'.
        changed = True
        while changed:
            changed = False
            to_remove = set()
            to_add = set()

            for c in active:
                if 0 <= c < W and grid[r][c] == "^":
                    splits += 1
                    to_remove.add(c)
                    if c - 1 >= 0:
                        to_add.add(c - 1)
                    if c + 1 < W:
                        to_add.add(c + 1)
                    changed = True

            if changed:
                active.difference_update(to_remove)
                active.update(to_add)

        # Step 2: beams now continue downward in the same columns
        # (nothing else happens in empty space)
        # Also drop anything that fell out of bounds.
        active = {c for c in active if 0 <= c < W}

    return splits


if __name__ == "__main__":
    grid = read_input()
    # Ensure rectangular (your input is)
    w = max(len(row) for row in grid)
    grid = [row.ljust(w, ".") for row in grid]  # pad with '.' just in case

    print(count_splits(grid))
