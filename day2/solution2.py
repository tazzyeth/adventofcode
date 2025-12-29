"""look for - repeat_ID

load file puzzleinput.txt

calculate numbers between the '-'

assess all numbers that are:

        are mirrored 
        or are made up of repeating numbers

calculate the addition of all numbers

print solution"""



def is_invalid(n: int) -> bool:
    s = str(n)
    length = len(s)

    for chunk_len in range(1, length // 2 + 1):
        if length % chunk_len != 0:
            continue

        if s[:chunk_len] * (length // chunk_len) == s:
            return True

    return False

def main():
    total = 0

    with open("puzzleinput.txt", "r") as f:
        data = f.read().strip()

    for r in data.split(","):
        start, end = map(int, r.split("-"))

        for n in range(start, end + 1):
            if is_invalid(n):
                total += n

    print(total)

if __name__ == "__main__":
    main()
