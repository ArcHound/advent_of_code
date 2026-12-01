# 2021-08

import logging
from collections import Counter

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        p_signal, p_output = line.strip().split(" | ")
        data.append((p_signal.split(" "), p_output.split(" ")))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    counter = 0
    for signal, output in data:
        counter += sum([1 for o in output if len(o) in [2, 3, 4, 7]])
    return counter


#   0:      1:      2:      3:      4:
#  aaaa    ....    aaaa    aaaa    ....
# b    c  .    c  .    c  .    c  b    c
# b    c  .    c  .    c  .    c  b    c
#  ....    ....    dddd    dddd    dddd
# e    f  .    f  e    .  .    f  .    f
# e    f  .    f  e    .  .    f  .    f
#  gggg    ....    gggg    gggg    ....
#
#   5:      6:      7:      8:      9:
#  aaaa    aaaa    aaaa    aaaa    aaaa
# b    .  b    .  .    c  b    c  b    c
# b    .  b    .  .    c  b    c  b    c
#  dddd    dddd    ....    dddd    dddd
# .    f  e    f  .    f  e    f  .    f
# .    f  e    f  .    f  e    f  .    f
#  gggg    gggg    ....    gggg    gggg
#
# 8xa, 6xb, 8xc, 7xd, 4xe, 9xf, 7xg
# determine e by counting
# determine b by counting
# determine f by counting
# find 1, determine c as not f
# find 7, determine a as not c,f
# find 4, determine d as not b,c,f
# last one is g

display = {
    0: "ABCEFG",
    1: "CF",
    2: "ACDEG",
    3: "ACDFG",
    4: "BCDF",
    5: "ABDFG",
    6: "ABDEFG",
    7: "ACF",
    8: "ABCDEFG",
    9: "ABCDFG",
}


def map_digits(signal_map):
    digit_map = dict()
    for i in range(10):
        digit_map["".join(sorted([signal_map[c] for c in display[i]]))] = i
    return digit_map


def map_signals(signal):
    signal_map = dict()
    c = Counter("".join(signal)).most_common()
    for label, count in c:
        if count == 4:
            signal_map["E"] = label
        elif count == 6:
            signal_map["B"] = label
        elif count == 9:
            signal_map["F"] = label
    one = [x for x in signal if len(x) == 2][0]
    for c in one:
        if c not in signal_map.values():
            signal_map["C"] = c
    seven = [x for x in signal if len(x) == 3][0]
    for c in seven:
        if c not in signal_map.values():
            signal_map["A"] = c
    four = [x for x in signal if len(x) == 4][0]
    for c in four:
        if c not in signal_map.values():
            signal_map["D"] = c
    for c in "abcdefg":
        if c not in signal_map.values():
            signal_map["G"] = c
    return signal_map


def part2(in_data, test=False):
    data = parse_data(in_data)
    counter = 0
    for signal, output in data:
        signal_map = map_signals(signal)
        digit_map = map_digits(signal_map)
        val = 0
        for o in output:
            val = val * 10 + digit_map["".join(sorted([x for x in o]))]
        counter += val
    return counter
