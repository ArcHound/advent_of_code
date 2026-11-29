# 2021-03

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append(line.strip())
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    high = 0
    low = 0
    data_len = len(data)
    for i in range(len(data[0])):
        counter = 0
        new_high = None
        for j in data:
            if j[i] == "1":
                counter += 1
        if counter * 2 > data_len:
            new_high = 1
        else:
            new_high = 0
        high = high * 2 + new_high
        low = low * 2 + (1 - new_high)
    return high * low


def filter_high(l, position, high):
    result = list()
    counter = 0
    new_high = None
    if len(l) == 1:
        return [l[0]]
    for p in l:
        if p[position] == "1":
            counter += 1
    if counter * 2 >= len(l):  # critical with equality!
        new_high = "1"
    elif counter * 2 < len(l):
        new_high = "0"
    for p in l:
        if p[position] == new_high and high:
            result.append(p)
        elif p[position] != new_high and not high:
            result.append(p)
    return result


def part2(in_data, test=False):
    data = parse_data(in_data)
    o2 = list(data)
    co2 = list(data)
    for i in range(len(data[0])):
        new_o2 = filter_high(o2, i, True)
        o2 = new_o2
        new_co2 = filter_high(co2, i, False)
        co2 = new_co2
    log.debug(o2[0])
    log.debug(co2[0])
    return int(o2[0], 2) * int(co2[0], 2)
