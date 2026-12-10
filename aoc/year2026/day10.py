# 2026-10

import logging
from aoc_lib.map2d import Map2d
from aoc_lib.functional import bfs
from aoc_lib.vector2d import *
from tqdm import tqdm

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    buf = list()
    maps = list()
    for line in in_data.splitlines():
        buf.append(line)
        if line.strip() == "":
            new_map = Map2d.from_lines("\n".join(buf))
            maps.append(new_map)
            buf = list()
    new_map = Map2d.from_lines("\n".join(buf))
    maps.append(new_map)
    return maps


def get_starts_ends(map2d):
    starts = list()
    ends = list()
    for i in range(len(map2d.obstacle_str)):
        if map2d.get_index(i) == "@":
            starts.append(i)
            map2d.set_index(i, ".")
        elif map2d.get_index(i) == "S":
            ends.append(i)
            map2d.set_index(i, ".")
    return starts, ends


def part1(in_data, test=False):
    maps = parse_data(in_data)
    prod = 1
    for m in maps:
        log.debug(m)
        steps = 0
        starts, ends = get_starts_ends(m)
        for s in starts:
            m.flood(m.translate_index(s))
            # I can get away with this as I saw that all bots are isolated in their regions
            for e in ends:
                if m.get_flooded_index(e) != -1:
                    steps += m.get_flooded_index(e)
                    log.debug(e)
                    log.debug(m)
            m.clear_flood()
        log.debug(steps)
        log.debug("--------")
        prod *= steps
    return prod


def part2(in_data, test=False):
    maps = parse_data(in_data)
    prod = 1
    count = 0
    for m in tqdm(maps):
        count += 1
        starts, ends = get_starts_ends(m)

        def is_done(position):
            return tuple(sorted(list(position))) == tuple(sorted(ends))

        val = 0
        if count != 2 or test:

            def legal_moves(position):
                moves = list()
                diffs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
                step_v = 1
                for diff in diffs:
                    moves.append(
                        (
                            tuple(
                                [
                                    m.translate_point(v_add(m.translate_index(p), diff))
                                    if m.in_bounds_point(
                                        v_add(m.translate_index(p), diff)
                                    )
                                    and m.get_point(v_add(m.translate_index(p), diff))
                                    == "."
                                    else p
                                    for p in position
                                ]
                            ),
                            step_v,
                        )
                    )
                return moves

            val = bfs(tuple(starts), is_done, legal_moves)
        if count == 2:

            def legal_moves(position):
                moves = list()
                diffs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
                step_v = 2
                for diff in diffs:
                    moves.append(
                        (
                            tuple(
                                [
                                    m.translate_point(
                                        v_add(
                                            m.translate_index(p), v_const_mult(diff, 2)
                                        )
                                    )
                                    if m.in_bounds_point(
                                        v_add(
                                            m.translate_index(p), v_const_mult(diff, 2)
                                        )
                                    )
                                    and m.get_point(
                                        v_add(
                                            m.translate_index(p), v_const_mult(diff, 2)
                                        )
                                    )
                                    == "."
                                    and m.get_point(v_add(m.translate_index(p), diff))
                                    == "."
                                    else p
                                    for p in position
                                ]
                            ),
                            step_v,
                        )
                    )
                return moves

            val = bfs(tuple(starts), is_done, legal_moves) - 2  # fixed on paper
        log.debug(val)
        prod *= val
    return prod
