import sys
from math import isqrt

START_OFFSET = 100000000000000


def parse(puzzle_input):
    values = {}
    for line in puzzle_input.splitlines():
        key, value = line.split(": ")
        values[key] = value
    return (
        values["Seed"],
        int(values["Password start"]),
        int(values["Password length"]),
    )


def letter_at(seed, position):
    while position >= len(seed):
        appended = position - len(seed)
        step = (isqrt(8 * appended + 1) - 1) // 2
        offset = appended - step * (step + 1) // 2
        position = 2 * step - offset
    return seed[position]


def password(seed, start, length):
    return "".join(
        letter_at(seed, position)
        for position in range(start - 1, start - 1 + length)
    )


def part1(puzzle_input):
    seed, start, length = parse(puzzle_input)
    return password(seed, start, length)


def part2(puzzle_input):
    seed, start, length = parse(puzzle_input)
    return password(seed, start + START_OFFSET, length)


if __name__ == "__main__":
    puzzle_input = sys.stdin.read()
    print("Part One:", part1(puzzle_input))
    print("Part Two:", part2(puzzle_input))
