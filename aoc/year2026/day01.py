# 2026-01

import logging
from collections import Counter

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append(int(line.strip()))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    c = Counter(data)
    x, y, z = c.most_common(3)
    return x[0] * y[0] * z[0]


def part2(in_data, test=False):
    data = parse_data(in_data)
    c = Counter(data)
    t = c.most_common()
    return t[-1][0] * t[-2][0] * t[-3][0]
