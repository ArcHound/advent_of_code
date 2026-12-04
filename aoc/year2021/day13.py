# 2021-13

import logging
from aoc_lib.map2d import Map2d

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    points = list()
    instructions = list()
    for line in in_data.splitlines():
        if "fold" in line:
            a, b, c = line.strip().split(" ")
            a, b = c.split("=")
            instructions.append((a, int(b)))
        elif "," in line:
            a, b = line.strip().split(",")
            points.append((int(a), int(b)))
    return points, instructions


def fold(state, axis, value):
    new_state = list()
    for point in state:
        if axis == "x":
            if point[0] < value:
                new_state.append(point)
            else:
                new_point = (value - (point[0] - value), point[1])
                new_state.append(new_point)
        elif axis == "y":
            log.debug(point)
            if point[1] < value:
                log.debug("simple")
                new_state.append(point)
            else:
                log.debug("inverse")
                new_point = (point[0], value - (point[1] - value))
                new_state.append(new_point)
    return list(set(new_state))


def part1(in_data, test=False):
    points, instructions = parse_data(in_data)
    state = fold(points, instructions[0][0], instructions[0][1])
    return len(state)


def part2(in_data, test=False):
    points, instructions = parse_data(in_data)
    for axis, value in instructions:
        points = fold(points, axis, value)
    map2d = Map2d.from_obstacle_list(points)
    log.critical(map2d)
    return "sorry, no OCR"
