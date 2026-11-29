# 2021-05

import logging
from collections import defaultdict
from aoc_lib.vector2d import *

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        one, two = line.strip().split(" -> ")
        a1, a2 = one.split(",")
        b1, b2 = two.split(",")
        data.append(((int(a1), int(a2)), (int(b1), int(b2))))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    point_counter = defaultdict(int)
    for line in data:
        a, b = line
        if a[0] != b[0] and a[1] != b[1]:
            continue
        elif a[0] == b[0] and a[1] == b[1]:
            point_counter[a] += 1
        elif a[0] == b[0]:
            start = min((a[1], b[1]))
            end = max((a[1], b[1]))
            for i in range(start, end + 1):
                point_counter[(a[0], i)] += 1
        elif a[1] == b[1]:
            start = min((a[0], b[0]))
            end = max((a[0], b[0]))
            for i in range(start, end + 1):
                point_counter[(i, a[1])] += 1
    return sum([1 for x in point_counter if point_counter[x] > 1])


def part2(in_data, test=False):
    data = parse_data(in_data)
    point_counter = defaultdict(int)
    for line in data:
        a, b = line
        if a[0] != b[0] and a[1] != b[1]:
            unit = v_one(v_diff(b, a))
            point = tuple(a)
            x_start = min((a[0], b[0]))
            x_end = max((a[0], b[0]))
            point_counter[point] += 1
            for i in range(x_end - x_start):
                point = v_add(point, unit)
                point_counter[point] += 1
        elif a[0] == b[0] and a[1] == b[1]:
            point_counter[a] += 1
        elif a[0] == b[0]:
            start = min((a[1], b[1]))
            end = max((a[1], b[1]))
            for i in range(start, end + 1):
                point_counter[(a[0], i)] += 1
        elif a[1] == b[1]:
            start = min((a[0], b[0]))
            end = max((a[0], b[0]))
            for i in range(start, end + 1):
                point_counter[(i, a[1])] += 1
    return sum([1 for x in point_counter if point_counter[x] > 1])
