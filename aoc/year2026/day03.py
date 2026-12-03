# 2026-03

import logging
from aoc_lib.map2d import Map2d

log = logging.getLogger("aoc_logger")


def part1(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    log.debug(map2d)
    counter = 0
    for i in range(len(map2d.obstacle_str)):
        if map2d.get_index(i) == "#":
            p = map2d.translate_index(i)
            for j in range(map2d.bounds[1][0] - p[0]):
                if j == 0:
                    continue
                if (
                    map2d.get_point((p[0] + j, p[1])) == "#"
                    and map2d.in_bounds_point((p[0], p[1] + j))
                    and map2d.get_point((p[0], p[1] + j)) == "#"
                    and map2d.get_point((p[0] + j, p[1] + j)) == "#"
                ):
                    counter += 1
    return counter


def part2(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    counter = 0
    for i in range(len(map2d.obstacle_str)):
        if map2d.get_index(i) == "#":
            p = map2d.translate_index(i)
            for j in range(map2d.bounds[1][0] - p[0]):
                for k in range(map2d.bounds[1][1] - p[1]):
                    diff = (j, k)
                    if diff == (0, 0) or j == 0:
                        continue
                    points = [
                        (p[0], p[1]),
                        (p[0] + diff[0], p[1] + diff[1]),
                        (p[0] - diff[1], p[1] + diff[0]),
                        (p[0] + diff[0] - diff[1], p[1] + diff[0] + diff[1]),
                    ]
                    if all(
                        [
                            map2d.in_bounds_point(x) and map2d.get_point(x) == "#"
                            for x in points
                        ]
                    ):
                        counter += 1
    return counter
