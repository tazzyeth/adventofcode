def main(filename="input.txt"):
    ranges = []

    # x = before '-', y = after '-'
    with open(filename, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.count("-") == 1:
                x, y = line.split("-")
                ranges.append((int(x), int(y)))

    ranges.sort()  # put in order by x

    fresh_ingredients = 0

    # merge while counting
    cur_x, cur_y = ranges[0]
    for x, y in ranges[1:]:
        if x <= cur_y + 1:              # overlap/touch
            cur_y = max(cur_y, y)       # extend current range
        else:
            fresh_ingredients += (cur_y - cur_x + 1)  # add finished range
            cur_x, cur_y = x, y

    fresh_ingredients += (cur_y - cur_x + 1)          # add last range

    print(fresh_ingredients)


main("input.txt")
