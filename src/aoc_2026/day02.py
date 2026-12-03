from collections import Counter
from pathlib import Path

ORDER = "roygbv"


def distance(a: str, b: str) -> int:
    d = (ORDER.index(b) - ORDER.index(a)) % len(ORDER)
    return d or len(ORDER)


def part1(text: str) -> int:
    current = "r"
    total = 0
    for letter in text:
        if letter not in ORDER:
            continue
        total += distance(current, letter)
        current = letter
    return total


def part2(text: str) -> int:
    counts = Counter(c for c in text if c in ORDER)
    current = "r"
    total = 0
    for _ in range(sum(counts.values())):
        i = ORDER.index(current)
        for d in range(len(ORDER), 0, -1):
            candidate = ORDER[(i + d) % len(ORDER)]
            if counts[candidate]:
                counts[candidate] -= 1
                total += d
                current = candidate
                break
    return total


if __name__ == "__main__":
    text = Path("inputs/day02/input1.txt").read_text()
    print(part1(text), part2(text))
