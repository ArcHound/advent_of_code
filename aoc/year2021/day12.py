# 2021-12

import logging
from collections import deque

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    pairs = list()
    for line in in_data.splitlines():
        one, two = line.strip().split("-")
        pairs.append((one, two))
    graph = dict()
    for a, b in pairs:
        if a not in graph:
            graph[a] = list()
        if b not in graph:
            graph[b] = list()
        graph[a].append(b)
        graph[b].append(a)
    return graph


def legal_moves_1(p, graph):
    return [x for x in graph[p[-1]] if (x.islower() and x not in p) or x.isupper()]


def bfs(start, end, graph, legal_moves):
    queue = deque()
    queue.append((start,))
    seen = {(start,)}
    counter = 0
    while len(queue) > 0:
        p = queue.popleft()
        seen.add(p)
        if end in p:
            log.debug(p)
            counter += 1
            continue
        for node in legal_moves(p, graph):
            new_p = p + (node,)
            if new_p not in seen:
                queue.append(new_p)
    return counter


def part1(in_data, test=False):
    graph = parse_data(in_data)
    counter = bfs("start", "end", graph, legal_moves_1)
    return counter


def legal_moves_2(p, graph):
    counter = dict()
    for x in p:
        if x.islower():
            if x not in counter:
                counter[x] = 0
            counter[x] += 1
    is_two = 2 in counter.values()
    valid_smalls = [
        x
        for x in graph
        if x != "start" and x.islower() and (not is_two or (is_two and x not in p))
    ]
    return [x for x in graph[p[-1]] if x in valid_smalls or x.isupper()]


def part2(in_data, test=False):
    graph = parse_data(in_data)
    counter = bfs("start", "end", graph, legal_moves_2)
    return counter
