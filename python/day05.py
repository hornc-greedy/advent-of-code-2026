import re
import sys


def press(button, value):
    if button.startswith("*"):
        return value * int(button[1:])
    elif button.startswith("/"):
        return value // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    elif button == "oct":
        return int(format(value, "o"))
    elif button == "bksp":
        return value // 10
    else:
        return int(str(value) + button)


def parse(puzzle_input):
    return re.findall(r"\[(.+?)\]", puzzle_input)


def part1(puzzle_input):
    buttons = parse(puzzle_input)
    reached = {0}
    next_round = set()
    for _ in range(3):
        for value in reached:
            for button in buttons:
                next_round.add(press(button, value))
        reached |= next_round
    return sum(reached)


def press_limited(button, value):
    result = press(button, value)
    if result > 9999:
        return value
    return result


def part2(puzzle_input):
    buttons = parse(puzzle_input)
    reached = {0}
    next_round = set()
    while True:
        count_before = len(reached)
        for value in reached:
            for button in buttons:
                next_round.add(press_limited(button, value))
        reached |= next_round
        if count_before == len(reached):
            break
    return sum(reached)


if __name__ == "__main__":
    puzzle_input = sys.stdin.read()
    print("Part One:", part1(puzzle_input))
    print("Part Two:", part2(puzzle_input))
