from functools import reduce
from pathlib import Path


def part1(text: list[str]) -> int:
    count_d: dict[int, int] = {}
    for line in text:
        value = int(line)
        count_d[value] = count_d.get(value, 0) + 1

    sorted_dict = dict(sorted(count_d.items(), key=lambda item: item[1], reverse=True))
    vals: list[int] = list(sorted_dict.keys())[:3]
    return reduce(lambda acc, x: acc * x, vals)


def part2(text: list[str]) -> int:
    count_d: dict[int, int] = {}
    for line in text:
        value = int(line)
        count_d[value] = count_d.get(value, 0) + 1

    sorted_dict = dict(sorted(count_d.items(), key=lambda item: item[1], reverse=False))
    vals: list[int] = list(sorted_dict.keys())[:3]
    return reduce(lambda acc, x: acc * x, vals)


if __name__ == "__main__":
    filepath = Path("inputs/day01/input1.txt")
    with open(filepath) as f:
        lines = f.readlines()
        print(f"part 1: {part1(lines)}")
        print(f"Part 2: {part2(lines)}")
