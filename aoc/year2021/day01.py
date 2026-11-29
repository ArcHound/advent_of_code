# 2021-01

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append(int(line.strip()))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    counter = 0
    for i in range(len(data) - 1):
        if data[i + 1] > data[i]:
            counter += 1
    return counter


def part2(in_data, test=False):
    data = parse_data(in_data)
    new_data = list()
    for i in range(
        len(data) - 2
    ):  # fuck off by one error, all my homies hate off by one errors
        new_data.append(data[i] + data[i + 1] + data[i + 2])
    counter = 0
    for i in range(len(new_data) - 1):
        if new_data[i + 1] > new_data[i]:
            counter += 1
    log.debug(new_data)
    return counter
