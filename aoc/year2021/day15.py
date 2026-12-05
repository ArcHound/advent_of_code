# 2021-15

import logging
from aoc_lib.map2d import Map2d
from aoc_lib.functional import bfs
from dataclasses import dataclass
import heapq

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    map2d = Map2d.from_lines(in_data)
    vals = [int(map2d.get_index(i)) for i in range(len(map2d.obstacle_str))]
    return map2d, vals


# if I specify order, I get comparisons as tuple, so steps have to be first
@dataclass(order=True)
class Position:
    steps: int
    index: int


def heapbfs(start, end, vals, map2d):
    queue = list()
    seen = set()
    heapq.heapify(queue)
    heapq.heappush(queue, Position(0, start))
    step_val = -1
    while len(queue) > 0:
        p = heapq.heappop(queue)
        if p.index in seen:
            continue
        seen.add(p.index)
        if p.steps > step_val and step_val != -1:
            continue
        if p.index == end:
            if p.steps < step_val or step_val == -1:
                step_val = p.steps
                continue
        for x in map2d.nearby_indexes(p.index):
            if x not in seen:
                heapq.heappush(queue, Position(p.steps + vals[x], x))
    return step_val


def part1(in_data, test=False):
    map2d, vals = parse_data(in_data)
    start = 0
    end = len(map2d.obstacle_str) - 1
    return heapbfs(start, end, vals, map2d)


def part2(in_data, test=False):
    map2d, vals = parse_data(in_data)
    log.debug(map2d.bounds)
    x_len = map2d.bounds[1][0]
    y_len = map2d.bounds[1][1]
    new_bounds = ((0, 0), (map2d.bounds[1][0] * 5, map2d.bounds[1][1] * 5))
    big_map2d = Map2d((25 * len(map2d.obstacle_str)) * ".", new_bounds)
    log.debug(big_map2d.bounds)
    for a in range(5):
        for b in range(5):
            for i in range(len(map2d.obstacle_str)):
                p = map2d.translate_index(i)
                val = (vals[i] + a + b - 1) % 9 + 1
                big_map2d.set_point((a * x_len + p[0], b * y_len + p[1]), str(val))
    big_vals = [int(big_map2d.get_index(i)) for i in range(len(big_map2d.obstacle_str))]
    log.debug(big_map2d)
    start = 0
    end = len(big_map2d.obstacle_str) - 1
    return heapbfs(start, end, big_vals, big_map2d)
