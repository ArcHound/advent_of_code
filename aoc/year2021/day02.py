# 2021-02

import logging
from aoc_lib.vector2d import *

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        d, v = line.split(" ")
        if d == "forward":
            data.append((int(v), 0))
        elif d == "down":
            data.append((0, int(v)))
        elif d == "up":
            data.append((0, -1 * int(v)))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    total = (0, 0)
    for v in data:
        total = v_add(total, v)
    return total[0] * total[1]


def part2(in_data, test=False):
    data = parse_data(in_data)
    total = (0, 0)
    aim = 0
    for v in data:
        aim += v[1]
        total = v_add(total, (v[0], v[0] * aim))
    return total[0] * total[1]
