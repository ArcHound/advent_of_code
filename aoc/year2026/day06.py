# 2026-06

import logging
from aoc_lib.vector2d import *

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    edges = list()
    for line in in_data.splitlines():
        f, t = line.strip().split("-")
        for i in t.split(","):
            edges.append((f, i))
    nodes = set([x[0] for x in edges] + [x[1] for x in edges])
    graph = dict()
    for n in nodes:
        graph[n] = set()
    for a, b in edges:
        graph[a].add(b)
        graph[b].add(a)
    for n in nodes:
        graph[n] = list(graph[n])
    return nodes, graph


def get_grid(nodes, graph):
    grid_map = dict()
    # pick a corner
    corner = [x for x in graph if len(graph[x]) == 2][0]
    grid_map[(0, 0)] = corner
    seen = set()
    seen.add(corner)
    # pick a direction
    pointer = graph[corner][0]
    position = (1, 0)
    grid_map[position] = pointer
    seen.add(pointer)
    # reach next corner
    while len(graph[pointer]) == 3:
        next_node = [
            x
            for x in graph[pointer]
            if x != pointer and len(graph[x]) <= 3 and x not in seen
        ][0]
        position = (position[0] + 1, 0)
        grid_map[position] = next_node
        pointer = next_node
        seen.add(pointer)
    # note the dimension
    x_len = position[0] + 1
    y = 0
    # go through the "rows"
    while len(seen) < len(nodes):
        y += 1
        for i in range(x_len):
            point = (i, y)
            # n = [x for x in graph[grid_map[(i,y-1)]] if x not in seen or (len(seen)==len(nodes)-1 and len(graph[x])==2)][0]
            n = [x for x in graph[grid_map[(i, y - 1)]] if x not in seen][0]
            grid_map[point] = n
            seen.add(n)
        log.debug(seen)
        log.debug(grid_map)
        log.debug("--------")
    log.debug(grid_map)
    y_len = y + 1
    return (x_len, y_len), grid_map


def part1(in_data, test=False):
    nodes, graph = parse_data(in_data)
    dims, grid_map = get_grid(nodes, graph)
    pos = (((dims[0] - 1) // 2), ((dims[1] - 1) // 2))
    return grid_map[pos]


def rotate_points(grid_map, dims):
    new_grid_map = dict()
    for x in range(dims[0]):
        for y in range(dims[1]):
            new_grid_map[(x, y)] = grid_map[(y, dims[0] - x - 1)]
    return new_grid_map


def flip_points(grid_map, dims):
    new_grid_map = dict()
    for x in range(dims[0]):
        for y in range(dims[1]):
            new_grid_map[(x, y)] = grid_map[(dims[0] - x - 1, y)]
    return new_grid_map


def check_diffs(grid_map, point_map):
    vals = {}
    for p in grid_map:
        if grid_map[p] in ["1", "2", "3"]:
            vals[grid_map[p]] = p
    log.debug(vals)
    return all(
        [
            v_diff(vals[x[0]], vals[x[1]]) == v_diff(point_map[x[0]], point_map[x[1]])
            for x in [("1", "2"), ("2", "3"), ("3", "1")]
        ]
    )


def part2(in_data, test=False):
    point_map = dict()
    target = 0
    if test:
        point_map = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
        target = "7"
    else:
        point_map = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
        target = "2026"
    nodes, graph = parse_data(in_data)
    dims, grid_map = get_grid(nodes, graph)
    done = False
    for flip in range(2):
        for rotation in range(4):
            grid_map = rotate_points(grid_map, dims)
            log.debug(grid_map)
            if check_diffs(grid_map, point_map):
                done = True
                log.debug("got'em")
                break
        if done:
            break
        grid_map = flip_points(grid_map, dims)
    one_point = None
    target_point = None
    for p in grid_map:
        if grid_map[p] == "1":
            one_point = p
    for p in grid_map:
        if grid_map[p] == target:
            target_point = p
    final_point = v_add(point_map["1"], v_diff(target_point, one_point))
    return f"{final_point[0]},{final_point[1]}"
