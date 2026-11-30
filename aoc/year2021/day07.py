# 2021-07

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    return [int(x) for x in in_data.strip().split(",")]


def part1(in_data, test=False):
    data = parse_data(in_data)
    median = sorted(data)[
        len(data) // 2
    ]  # seems like the median is the position to align on
    return sum([abs(x - median) for x in data])  # then here's the fuel cost


# the classic formula to sum numbers up to n, inclusive
def sum_num(n):
    return n * (n + 1) // 2


def part2(in_data, test=False):
    data = parse_data(in_data)
    start = min(data)
    end = max(data)
    minimum = -1
    min_val = -1
    # it's there somewhere
    for i in range(start, end + 1):  # inclusive
        val = sum([sum_num(abs(x - i)) for x in data])
        if val < min_val or min_val == -1:
            minimum = i
            min_val = val
    return min_val
