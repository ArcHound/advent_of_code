# 2021-06

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    return [int(x) for x in in_data.strip().split(",")]


def calc_fish_table(days):
    # start with 9 days, then new fish every 7 days
    # if we start at day 0, then first new fish is on day 9
    # then on 2 mod 7
    fish_table = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
    for i in range(10, days + 1):  # inclusive
        total = 0
        for j in range(9, i + 1, 7):  # inclusive
            total += 1 + fish_table[i - j]  # add one fish and all fishes it'd add
        fish_table.append(total)
    return fish_table


def part1(in_data, test=False):
    data = parse_data(in_data)
    total_days = 80
    fish_table = calc_fish_table(total_days + 8)  # need to pad a bit
    return sum([1 + fish_table[total_days + 8 - x] for x in data])


def part2(in_data, test=False):
    data = parse_data(in_data)
    total_days = 256
    fish_table = calc_fish_table(total_days + 8)
    return sum([1 + fish_table[total_days + 8 - x] for x in data])
