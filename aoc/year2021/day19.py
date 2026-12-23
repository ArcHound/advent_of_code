# 2021-19

import logging
from aoc_lib.vector3d import *
from tqdm import tqdm
import random

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    point_buf = list()
    for line in in_data.splitlines():
        if "---" in line and len(point_buf) > 0:
            data.append(point_buf)
            point_buf = list()
        elif "," in line:
            x, y, z = line.strip().split(",")
            point_buf.append(Point3d(int(x), int(y), int(z)))
    data.append(point_buf)
    return data


def calc_list_distances(scanner_data):
    dists = list()
    for i in range(len(scanner_data)):
        for j in range(i):
            dists.append((distance_sq(scanner_data[i], scanner_data[j]), i, j))
    return dists


def overlap(dist1, dist2):
    dist1_raw = [x[0] for x in dist1]
    count_overlaping = 0
    overlapping_dists = list()
    for d, x, y in dist2:
        if d in dist1_raw:
            count_overlaping += 1
            x2, y2 = [(z[1], z[2]) for z in dist1 if z[0] == d][0]  # pray it's unique
            overlapping_dists.append((d, (x2, y2), (x, y)))
    overlap12 = count_overlaping >= 66
    old_points = [x[1][0] for x in overlapping_dists] + [
        x[1][1] for x in overlapping_dists
    ]
    new_points = [x[2][0] for x in overlapping_dists] + [
        x[2][1] for x in overlapping_dists
    ]
    return overlap12, count_overlaping, overlapping_dists


def add_points(points, observed_distances, data, dist_master, seen):
    movement = True
    sc_points = [0 for i in data]
    while movement:
        movement = False
        for i in range(len(data)):
            log.debug(i)
            if i in seen:
                continue
            t, c, d = overlap(observed_distances, dist_master[i])
            fixed = False
            if t:
                log.debug(f"rotating {i}")
                # rotate all points
                rotations = [get_all_cube_rotations(x) for x in data[i]]
                # pick one edge, there are two possibilities to map
                for ij in range(len(d)):
                    dist, old_edge, new_edge = d[ij]
                    for j in range(24):
                        rotated = [rotations[k][j] for k in range(len(rotations))]
                        # try two offsets
                        for p in new_edge:
                            offset = v_diff(points[old_edge[0]], rotated[p])
                            rotated_offset = [v_add(r, offset) for r in rotated]
                            # if we have 12 matches, that's it
                            counter = 0
                            for rp in rotated_offset:
                                if i == 15:
                                    log.debug(rp)
                                if rp in points:
                                    counter += 1
                            if counter >= 12:
                                # add new points to observed_distances
                                point_map = dict()
                                for k in range(len(rotated_offset)):
                                    rp = rotated_offset[k]
                                    if rp in points:
                                        point_map[k] = points.index(rp)
                                    else:
                                        points.append(rp)
                                        point_map[k] = len(points) - 1
                                log.debug(point_map)
                                for obd in dist_master[i]:
                                    observed_distances.add(
                                        (obd[0], point_map[obd[1]], point_map[obd[2]])
                                    )
                                # cross out this i to seen
                                seen.add(i)
                                movement = True
                                fixed = True
                                sc_points[i] = offset
                                log.debug("fixed!")
                            if fixed:
                                break
                        if fixed:
                            break
                    if fixed:
                        break
    return seen, points, observed_distances, sc_points


def part1(in_data, test=False):
    data = parse_data(in_data)
    dist_master = [calc_list_distances(entry) for entry in data]
    seen = {0}
    points = [x for x in data[0]]
    observed_distances = set([x for x in dist_master[0]])
    seen, points, observed_distances, sc_points = add_points(
        points, observed_distances, data, dist_master, seen
    )
    return len(points)


def part2(in_data, test=False):
    data = parse_data(in_data)
    dist_master = [calc_list_distances(entry) for entry in data]
    seen = {0}
    points = [x for x in data[0]]
    observed_distances = set([x for x in dist_master[0]])
    seen, points, observed_distances, sc_points = add_points(
        points, observed_distances, data, dist_master, seen
    )
    sc_points[0] = Point3d(0, 0, 0)
    max_val = 0
    log.debug(sc_points)
    for i in range(len(sc_points)):
        for j in range(i):
            v = v_abs_val(v_diff(sc_points[i], sc_points[j]))
            if v > max_val:
                max_val = v
    return max_val
