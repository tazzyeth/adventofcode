"""look for - repeat_ID

load file puzzleinput.txt

calculate numbers between the '-'

assess all numbers that are mirrored

calculate the addition of all numbers

print solution"""



def is_repeated_twice(n: int) -> bool:
    s = str(n)
    if len(s) % 2 != 0:
        return False
    half = len(s) // 2
    return s[:half] == s[half:]

def main():
    total = 0

    with open("puzzleinput.txt", "r") as f:
        data = f.read().strip()

    ranges = data.split(",")

    for r in ranges:
        start, end = map(int, r.split("-"))

        for n in range(start, end + 1):
            if is_repeated_twice(n):
                total += n

    print(total)

if __name__ == "__main__":
    main()
