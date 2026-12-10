# 2026-09

import logging
from aoc_lib.map2d import Map2d
from aoc_lib.vector2d import *

log = logging.getLogger("aoc_logger")

parts = "7JLF-|"

diff_map = {(1, 0): "7J-", (-1, 0): "LF-", (0, 1): "JL|", (0, -1): "7F|"}

orient_map = {
    ((0, 1), (1, 0)): "F",
    ((-1, 0), (0, 1)): "7",
    ((-1, 0), (0, -1)): "J",
    ((0, -1), (1, 0)): "L",
    ((-1, 0), (1, 0)): "-",
    ((0, -1), (0, 1)): "|",
}

part_print_map = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def orient(point, others):
    diffs = tuple(sorted([v_diff(x, point) for x in others]))
    return orient_map[diffs]


def evaluate_print_difficulty(point, val):
    return part_print_map[val] * (1 + point[1] + 1000 * point[0])


def fill(map2d):
    x_len = map2d.bounds[1][0]
    y_len = map2d.bounds[1][1]
    filled = dict()
    # corners
    corner_map = {
        (0, 0): "F",
        (x_len - 1, 0): "7",
        (0, y_len - 1): "L",
        (x_len - 1, y_len - 1): "J",
    }
    for corner in corner_map:
        if map2d.get_point(corner) == ".":
            filled[corner] = corner_map[corner]
            map2d.set_point(corner, corner_map[corner])
    log.debug(map2d)
    movement = True
    while movement:
        movement = False
        for x in range(x_len):
            for y in range(y_len):
                point = (x, y)
                if map2d.get_point(point) != ".":
                    continue
                neighbors = map2d.nearby_points(point)
                # assume map is valid and I did it correctly
                connected = [
                    n
                    for n in neighbors
                    if map2d.get_point(n) in diff_map[v_diff(n, point)]
                ]
                obstacles = [
                    n
                    for n in neighbors
                    if (
                        map2d.get_point(n) not in diff_map[v_diff(n, point)]
                        and map2d.get_point(n) != "."
                    )
                    or map2d.get_point(n) == "#"
                ]
                if len(connected) == 2:
                    val = orient(point, connected)
                    filled[point] = val
                    map2d.set_point(point, val)
                    movement = True
                elif len(neighbors) - len(obstacles) == 2:
                    others = [n for n in neighbors if n not in obstacles]
                    val = orient(point, others)
                    filled[point] = val
                    map2d.set_point(point, val)
                    movement = True
    return filled


def part1(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    x_len = map2d.bounds[1][0]
    y_len = map2d.bounds[1][1]
    filled = fill(map2d)
    return sum(
        [
            evaluate_print_difficulty((x, y), map2d.get_point((x, y)))
            for x in range(x_len)
            for y in range(y_len)
            if map2d.get_point((x, y)) in parts
        ]
    )


def part2(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    x_len = map2d.bounds[1][0]
    y_len = map2d.bounds[1][1]
    filled = fill(map2d)
    log.debug(map2d)
    return "part2 output 2026-09"
