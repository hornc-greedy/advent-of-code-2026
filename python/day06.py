import sys
from collections import defaultdict, deque


def parse(puzzle_input):
    connections = defaultdict(set)
    for line in puzzle_input.splitlines():
        light, rest = line.split("-")
        targets = rest.split(",")
        for target in targets:
            connections[light].add(target)
            connections[target].add(light)
    return connections


def distances_from(start, connections):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbour in connections[light]:
            if neighbour not in distances:
                distances[neighbour] = distances[light] + 1
                queue.append(neighbour)
    return distances


def find_corners(connections):
    corners = [
        light
        for light, neighbours in connections.items()
        if len(neighbours) == 2
    ]
    return corners


def part1(puzzle_input):
    connections = parse(puzzle_input)

    corners = find_corners(connections)

    tables = [distances_from(light, connections) for light in corners]
    for light in connections:
        distances = {table[light] for table in tables}
        if len(distances) == 1:
            return int(light)


def find_coordinate(rows, columns, start, expected2, expected3):
    for positions in [rows, columns]:
        for direction in [1, -1]:
            guess2 = start + direction * (positions["2"] - positions["1"])
            guess3 = start + direction * (positions["3"] - positions["1"])
            if guess2 == expected2 and guess3 == expected3:
                return start + direction * (positions["2026"] - positions["1"])


def part2(puzzle_input):
    connections = parse(puzzle_input)
    size = int(len(connections) ** 0.5)

    corners = find_corners(connections)

    first_corner = corners[0]
    first_distances = distances_from(first_corner, connections)
    for corner in corners:
        if first_distances[corner] == size - 1:
            second_corner = corner
            break
    second_distances = distances_from(second_corner, connections)

    rows = {}
    columns = {}
    for light in connections:
        for row in range(size):
            for column in range(size):
                to_first = row + column
                to_second = row + (size - 1 - column)
                if (
                        to_first == first_distances[light]
                        and to_second == second_distances[light]
                ):
                    rows[light] = row
                    columns[light] = column

    x = find_coordinate(rows, columns, 47, 29, 56)
    y = find_coordinate(rows, columns, 30, 59, 35)
    return f"{x},{y}"


if __name__ == "__main__":
    puzzle_input = sys.stdin.read()
    print("Part One:", part1(puzzle_input))
    print("Part Two:", part2(puzzle_input))
