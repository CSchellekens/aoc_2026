from __future__ import annotations

from collections.abc import Iterable, Set
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Point) -> Point:
        return Point(self.x - other.x, self.y - other.y)

    def rot90(self) -> Point:
        return Point(-self.y, self.x)


def count_squares(points: Set[Point], pairs: Iterable[tuple[Point, Point]]) -> int:
    counter = 0
    for a, b in pairs:
        side = (b - a).rot90()
        c = b + side
        d = c + side.rot90()
        if c in points and d in points:
            counter += 1
    return counter


def part1(text: list[str]) -> int:
    counter = 0
    points: set[Point] = set()
    for y in range(len(text)):
        for x in range(len(text[y])):
            if text[y][x] == "#":
                points.add(Point(x, y))
    filtered_pairs = (
        (p1, p2) for p1 in points for p2 in points if (p1 != p2) and (p1.y == p2.y)
    )
    counter = count_squares(points, filtered_pairs)
    return counter // 2


def part2(text: list[str]) -> int:
    counter = 0
    points: set[Point] = set()
    for y in range(len(text)):
        for x in range(len(text[y])):
            if text[y][x] == "#":
                points.add(Point(x, y))
    filtered_pairs = ((p1, p2) for p1 in points for p2 in points if (p1 != p2))
    counter = count_squares(points, filtered_pairs)
    return counter // 4


if __name__ == "__main__":
    file = Path("inputs/day03/input1.txt")
    with open(file) as f:
        lines = f.readlines()
        lines = [line.rstrip() for line in lines]
        print(part1(lines), part2(lines))
