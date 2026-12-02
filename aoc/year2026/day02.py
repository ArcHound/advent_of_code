# 2026-02

import logging
from aoc_lib.combinatorics import permutations

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    return ["r"] + [x for x in in_data.strip()]


def calc_distances():
    path = "roygbvroygbv"
    points = ["r", "o", "y", "g", "b", "v"]
    distances = dict()
    for i in points:
        for j in points:
            if i + j in distances:
                continue
            started = False
            start = 0
            end = 0
            for k in range(len(path)):
                if not started and path[k] == i:
                    started = True
                    start = k
                elif started and path[k] == j:
                    end = k
                    break
            distances[i + j] = end - start
    return distances


def part1(in_data, test=False):
    data = parse_data(in_data)
    distances = calc_distances()
    log.debug(distances)
    total = 0
    for i in range(len(data) - 1):
        total += distances[data[i] + data[i + 1]]
        log.debug(total)
    return total


def part2(in_data, test=False):
    data = parse_data(in_data)
    distances = calc_distances()
    # this time I'll count it myself
    counter = dict()
    for c in data:
        if c not in counter:
            counter[c] = 0
        counter[c] += 1
    # aha, tricky Eric strikes again - one color is missing, so approach assuming all colors would fail.
    # but we can find the maximum value of sorted colors we have
    colors = list(counter.keys())
    max_val = 0
    max_per = list()
    for p in permutations(colors):
        if p[0] != "r":
            continue  # red has to be first
        val = 0
        for i in range(len(p) - 1):
            val += distances[p[i] + p[i + 1]]
        if val > max_val:
            max_val = val
            max_per = list(p)
    total = max_val
    for c in colors:
        total += 6 * (counter[c] - 1)
    return total
