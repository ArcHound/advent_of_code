# 2026-04

import logging
from tqdm import tqdm

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append(line.strip())
    return data


def calc_patterns(pat_len=7):
    patterns = dict()
    colors = ["r", "o", "y", "g", "b", "v"]
    if pat_len == 1:
        patterns[1] = colors
    else:
        patterns = calc_patterns(pat_len - 1)
        patterns[pat_len] = list()
        for p in patterns[pat_len - 1]:
            for c in colors:
                patterns[pat_len].append(c + p)
    return patterns


def matches(exp, pattern):
    still_matches = True
    for i in range(len(exp)):
        if exp[i] != pattern[i % len(pattern)] and exp[i] != "?":
            still_matches = False
            break
    return still_matches


def part1(in_data, test=False):
    data = parse_data(in_data)
    patterns = calc_patterns(7)
    log.debug(patterns[3])
    total = 0
    log.debug(matches("rgbrgbrgbr", "rgb"))
    for exp in tqdm(data):
        # assuming there's no pattern longer than 8, quick check confirms
        done = False
        for i in range(7):
            for p in patterns[i + 1]:
                if matches(exp, p):
                    total += i + 1
                    done = True
                    break
            if done:
                break
        if not done:
            total += 8
    return total


def part2(in_data, test=False):
    data = parse_data(in_data)
    looong = "".join(data)
    len_long = len(looong)
    total = 0
    for i in tqdm(range(1, len_long + 1)):
        still_matches = True
        for j in range(len_long):
            if looong[j] == "?":
                continue
            else:
                for k in range(j, len_long, i):
                    if looong[j] != looong[k] and looong[k] != "?":
                        still_matches = False
                        break
            if not still_matches:
                break
        if still_matches:
            total = i
            break
    return total
