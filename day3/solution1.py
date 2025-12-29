""" find the joltage of batteries

joltage = largest double digit you can make of the banks 
            digits going left to right

def bankchecker (checks for joltage)

total_joltage = sum of all joltage"""


def bankchecker(bank: str) -> int:
    # bank is a string of digits, left to right
    digits = [int(d) for d in bank]
    best_joltage = 0

    for i in range(len(digits)):
        for j in range(i + 1, len(digits)):
            joltage = digits[i] * 10 + digits[j]
            if joltage > best_joltage:
                best_joltage = joltage

    return best_joltage


def main():
    total_joltage = 0

    with open("puzzleinput.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            joltage = bankchecker(line)
            total_joltage += joltage

    print(total_joltage)


if __name__ == "__main__":
    main()

