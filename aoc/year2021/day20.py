# 2021-20

import logging
from aoc_lib.map2d import Map2d
from aoc_lib.vector2d import *
from tqdm import tqdm

log = logging.getLogger("aoc_logger")

directions = [
    (-1, -1),
    (0, -1),
    (1, -1),
    (-1, 0),
    (0, 0),
    (1, 0),
    (-1, 1),
    (0, 1),
    (1, 1),
]


def parse_data(in_data):
    instructions = ""
    mapbuf = ""
    counter = 0
    for line in in_data.splitlines():
        counter += 1
        if counter == 1:
            instructions = line.strip()
        elif line.strip() == "":
            continue
        else:
            mapbuf += line.strip() + "\n"
    map2d = Map2d.from_lines(mapbuf)
    return instructions, map2d


def get_bounds(points):
    min_x = points[0][0]
    min_y = points[0][1]
    max_x = points[0][0]
    max_y = points[0][1]
    for p in points:
        min_x = p[0] if p[0] < min_x else min_x
        min_y = p[1] if p[1] < min_y else min_y
        max_x = p[0] if p[0] > max_x else max_x
        max_y = p[1] if p[1] > max_y else max_y
    return ((min_x, min_y), (max_x, max_y))


def enhance(points, instructions, other_pixels):
    bounds = get_bounds(points)
    other_map = {".": instructions[0], "#": instructions[511]}
    new_other = other_map[other_pixels]
    new_points = list()
    for x in range(bounds[0][0] - 1, bounds[1][0] + 2):  # inclusive, padded
        for y in range(bounds[0][1] - 1, bounds[1][1] + 2):  # inclusive, padded
            p = (x, y)
            sq_points = [v_add(d, p) for d in directions]
            inst_index = 0
            for sp in sq_points:
                tv = (
                    0
                    if (other_pixels == "." and sp not in points)
                    or (other_pixels == "#" and sp in points)
                    else 1
                )
                inst_index = inst_index * 2 + tv
            new_val = instructions[inst_index]
            if new_val != new_other:
                new_points.append(p)
    return new_points, new_other


def part1(in_data, test=False):
    instructions, map2d = parse_data(in_data)
    other_pixels = "."
    points = list()
    for i in range(len(map2d.obstacle_str)):
        if map2d.get_index(i) == "#":
            points.append(map2d.translate_index(i))
    for i in range(2):
        points, other_pixels = enhance(points, instructions, other_pixels)
    # I bet they don't want to hear infinity
    return len(points)


def part2(in_data, test=False):
    instructions, map2d = parse_data(in_data)
    other_pixels = "."
    points = list()
    for i in range(len(map2d.obstacle_str)):
        if map2d.get_index(i) == "#":
            points.append(map2d.translate_index(i))
    for i in tqdm(range(50)):
        points, other_pixels = enhance(points, instructions, other_pixels)
    # I bet they don't want to hear infinity
    return len(points)
