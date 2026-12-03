# 2021-10

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append([x for x in line.strip()])
    return data


def parse_brackets(row):
    opening = {"(": ")", "[": "]", "{": "}", "<": ">"}
    closing = {")": "(", "]": "[", "}": "{", ">": "<"}
    stack = list()
    for i in range(len(row)):
        c = row[i]
        if c in opening:
            stack.append(c)
        elif c in closing:
            if closing[c] == stack[-1]:
                stack = stack[:-1]
            else:
                raise ValueError(f"Corrupted: {i}, {c}")
    fill = list()
    for i in range(len(stack)):
        fill.append(opening[stack[len(stack) - 1 - i]])
    return fill


def part1(in_data, test=False):
    data = parse_data(in_data)
    scoring = {")": 3, "]": 57, "}": 1197, ">": 25137}
    total = 0
    for row in data:
        try:
            parse_brackets(row)
        except ValueError as e:
            if "Corrupted: " in str(e):
                a, b = str(e)[11:].split(", ")
                pos = int(a)
                char = b
                total += scoring[char]
    return total


def score(fill):
    scoring = {")": 1, "]": 2, "}": 3, ">": 4}
    total = 0
    for c in fill:
        total = total * 5 + scoring[c]
    return total


def part2(in_data, test=False):
    data = parse_data(in_data)
    scores = list()
    for row in data:
        try:
            fill = parse_brackets(row)
            scores.append(score(fill))
        except ValueError as e:
            pass
    scores.sort()
    return scores[len(scores) // 2]
