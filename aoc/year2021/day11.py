# 2021-11

import logging
from aoc_lib.map2d import Map2d

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    map2d = Map2d.from_lines(in_data)
    octopuses = [int(map2d.get_index(i)) for i in range(len(map2d.obstacle_str))]
    return map2d, octopuses


def step(map2d, octopuses):
    new_octopuses = [octopuses[i] + 1 for i in range(len(octopuses))]
    flashed = [False for i in range(len(octopuses))]
    #  log.debug(octopuses)
    # log.debug(new_octopuses)
    flashes = 0
    movement = False
    if all([x <= 9 for x in new_octopuses]):
        movement = False
    else:
        movement = True
    while movement:
        movement = False
        for i in range(len(new_octopuses)):
            if new_octopuses[i] >= 10 and not flashed[i]:
                # log.debug(map2d.translate_index(i))
                movement = True
                flashes += 1
                flashed[i] = True
                for ni in map2d.nearby_indexes(i, diagonal=True):
                    # log.debug(map2d.translate_index(i))
                    new_octopuses[ni] += 1
    for i in range(len(new_octopuses)):
        if new_octopuses[i] >= 10:
            new_octopuses[i] = 0
        map2d.set_index(i, str(new_octopuses[i]))
    return flashes, new_octopuses


def part1(in_data, test=False):
    map2d, octopuses = parse_data(in_data)
    total = 0
    log.debug(map2d)
    for i in range(100):
        # log.debug(i)
        flashes, octopuses = step(map2d, octopuses)
        if i % 10 == 9 or i < 10:
            log.debug(map2d)
        total += flashes
        # log.debug("-------------------------")
    return total


def part2(in_data, test=False):
    map2d, octopuses = parse_data(in_data)
    done = False
    i = 0
    while not done:
        i += 1
        flashes, octopuses = step(map2d, octopuses)
        if flashes == len(octopuses):
            done = True
    return i
