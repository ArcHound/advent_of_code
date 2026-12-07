# 2021-17

import logging
from aoc_lib.vector2d import *
from tqdm import tqdm

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    a, b = in_data.strip().split(": ")[1].split(", ")
    x = a[2:].split("..")
    y = b[2:].split("..")
    return ((int(x[0]), int(y[0])), (int(x[1]), int(y[1])))


def step(position, velocity):
    new_position = v_add(position, velocity)
    v_x = 0
    if velocity[0] != 0:
        v_x = velocity[0] - 1 if velocity[0] > 0 else velocity[0] + 1
    new_velocity = (v_x, velocity[1] - 1)
    return new_position, new_velocity


def in_bounds(position, bounds):
    return (
        position[0] >= bounds[0][0]
        and position[0] <= bounds[1][0]
        and position[1] >= bounds[0][1]
        and position[1] <= bounds[1][1]
    )


def part1(in_data, test=False):
    bounds = parse_data(in_data)
    log.debug(bounds)
    max_y = -1
    for x in range(200):
        for y in range(500):
            point = (0, 0)
            velocity = (x, y)
            y = 0
            hit = False
            while point[0] <= bounds[1][0] and point[1] >= bounds[0][1]:
                point, velocity = step(point, velocity)
                if point[1] > y:
                    y = point[1]
                if in_bounds(point, bounds):
                    hit = True
                    break
            if hit and y > max_y:
                max_y = y
    return max_y


def part2(in_data, test=False):
    bounds = parse_data(in_data)
    counter = 0
    for x in tqdm(range(200)):
        for y in range(-200, 800):
            point = (0, 0)
            velocity = (x, y)
            y = 0
            hit = False
            while point[0] <= bounds[1][0] and point[1] >= bounds[0][1]:
                point, velocity = step(point, velocity)
                if point[1] > y:
                    y = point[1]
                if in_bounds(point, bounds):
                    hit = True
                    break
            if hit:
                counter += 1
    return counter
