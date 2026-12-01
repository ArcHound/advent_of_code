# 2021-09

import logging
from aoc_lib.map2d import Map2d

log = logging.getLogger("aoc_logger")


def get_low_points(map2d):
    low_points = list()
    for i in range(len(map2d.obstacle_str)):
        if all(
            [
                int(map2d.get_index(x)) > int(map2d.get_index(i))
                for x in map2d.nearby_indexes(i)
            ]
        ):
            low_points.append(map2d.translate_index(i))
    return low_points


def part1(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    log.debug(map2d)
    low_points = get_low_points(map2d)
    log.debug(low_points)
    return sum([1 + int(map2d.get_point(point)) for point in low_points])


def part2(in_data, test=False):
    map2d = Map2d.from_lines(in_data)
    low_points = get_low_points(map2d)
    basin_vals = list()
    for point in low_points:
        queue = [point]
        visited = set()
        while len(queue) > 0:
            p = queue.pop(0)
            if p in visited:
                continue
            visited.add(p)
            p_val = int(map2d.get_point(p))
            for q in map2d.nearby_points(p):
                q_val = int(map2d.get_point(q))
                if q not in queue and q_val > p_val and q_val < 9:
                    queue.append(q)
        basin_vals.append(len(visited))
    basin_vals.sort(reverse=True)
    return basin_vals[0] * basin_vals[1] * basin_vals[2]
