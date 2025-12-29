""" 
fresh_ingredients = 0

x = evything before - 
y = everything after -

fresh_range = (x - y)

ingredients = lines ints and with no -
 
def main check_ingredients 
    if ingredients fall between x and y 
        fresh_ingredients + 1"""


fresh_ingredients = 0

def main(filename="input.txt"):
    global fresh_ingredients

    ranges = []
    ingredients = []

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # int-int  → range
            if line.count("-") == 1:
                x, y = line.split("-")
                x = int(x)
                y = int(y)
                ranges.append((x, y))

            # int → ingredient
            else:
                ingredients.append(int(line))

    # check ingredients
    for ing in ingredients:
        for x, y in ranges:
            if x <= ing <= y:
                fresh_ingredients += 1
                break

    print(fresh_ingredients)


main("input.txt")
