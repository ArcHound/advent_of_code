# 2021-14

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    start = ""
    rules = dict()
    for line in in_data.splitlines():
        if " -> " in line:
            a, b = line.strip().split(" -> ")
            rules[a] = b
        elif len(line.strip()) > 0:
            start = line.strip()
    alphabet = sorted(
        list(set([y for x in rules for y in x] + [rules[x] for x in rules]))
    )
    return start, rules, alphabet


def pre_compute(rules, depth, alphabet):
    table = dict()
    for key in rules:
        table[key] = dict()
        table[key][1] = tuple(
            [sum([1 for y in key + rules[key] if y == x]) for x in alphabet]
        )
    for i in range(2, depth):
        for key in rules:
            prod = tuple(
                [
                    table[key[0] + rules[key]][i - 1][j]
                    + table[rules[key] + key[1]][i - 1][j]
                    for j in range(len(alphabet))
                ]
            )
            table[key][i] = tuple(
                [
                    prod[x] - 1 if alphabet[x] == rules[key] else prod[x]
                    for x in range(len(prod))
                ]
            )
    return table


def apply_table(start, table, alphabet, depth):
    alphabet_map = {alphabet[i]: i for i in range(len(alphabet))}
    final_v = tuple([0 for x in alphabet])
    for i in range(len(start) - 1):
        new_v = [0 for x in alphabet]
        for j in range(len(final_v)):
            new_v[j] = final_v[j] + table[start[i] + start[i + 1]][depth][j]
        final_v = new_v
    new_v = [x for x in final_v]
    for i in range(1, len(start) - 1):
        new_v[alphabet_map[start[i]]] -= 1
    return max(new_v) - min(new_v)


def part1(in_data, test=False):
    start, rules, alphabet = parse_data(in_data)
    table = pre_compute(rules, 12, alphabet)
    return apply_table(start, table, alphabet, 10)


def part2(in_data, test=False):
    start, rules, alphabet = parse_data(in_data)
    table = pre_compute(rules, 42, alphabet)
    return apply_table(start, table, alphabet, 40)
