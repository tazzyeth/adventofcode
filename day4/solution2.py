"""
toilet_role_removed = 0
when def main runs 
    toilet_rolls_removed = toilet_rolls_removed + toilet rolls +


"""

toilet_rolls_removed = 0

def check_toilet_rolls(grid):
    global toilet_rolls_removed

    rows = len(grid)
    cols = len(grid[0])

    directions = [(-1,-1),(-1,0),(-1,1),
                  ( 0,-1),       ( 0,1),
                  ( 1,-1),( 1,0),( 1,1)]

    to_remove = []          # marks for this round
    removed_this_round = 0

    r = 0
    while r < rows:
        c = 0
        while c < cols:

            if grid[r][c] == "@":
                adjacent = 0

                for dr, dc in directions:
                    rr = r + dr
                    cc = c + dc

                    if 0 <= rr < rows and 0 <= cc < cols:
                        if grid[rr][cc] == "@":
                            adjacent += 1

                if adjacent < 4:
                    to_remove.append((r, c))

            c += 1
        r += 1

    # remove in a batch
    for r, c in to_remove:
        grid[r][c] = "."
        toilet_rolls_removed += 1
        removed_this_round += 1

    return removed_this_round


def main(filename="input.txt"):
    with open(filename, "r") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    while True:
        removed = check_toilet_rolls(grid)
        if removed == 0:
            break

    print(toilet_rolls_removed)


main("input.txt")
