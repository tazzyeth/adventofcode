"""toilet_rolls = 0

def check_toilet_rolls
    from (input.txt) 


if i = '@@@@@@@'
    toilet_rolls + 1

else check_toilet_rolls

main check_toilet_rolls
    run end"""

toilet_rolls = 0

def check_toilet_rolls(filename="input.txt"):
    global toilet_rolls

    with open(filename, "r") as f:
        grid = [line.strip() for line in f if line.strip()]

    rows = len(grid)
    cols = len(grid[0])

    directions = [(-1,-1),(-1,0),(-1,1),
                  ( 0,-1),       ( 0,1),
                  ( 1,-1),( 1,0),( 1,1)]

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
                    toilet_rolls += 1

            c += 1
        r += 1


def main():
    check_toilet_rolls("input.txt")
    print(toilet_rolls)

main()
