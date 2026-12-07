# 2026-07

import logging
from dataclasses import dataclass
from enum import Enum
import numpy as np

log = logging.getLogger("aoc_logger")


class LineType(Enum):
    At = 1
    From = 2
    Between = 3


@dataclass
class Line:
    point: str
    line_type: LineType
    param_a: str
    param_b: str


def parse_point_or_label(token):
    result = None
    if "," in token:
        x, y = token.split(",")
        result = (int(x), int(y))
    else:
        result = token
    return result


def parse_data(in_data):
    lines = list()
    for line in in_data.splitlines():
        tokens = line.strip().split(" ")
        point = tokens[0]
        if "at" in tokens:
            lines.append(
                Line(point, LineType.At, parse_point_or_label(tokens[3]), None)
            )
        elif "from" in tokens:
            lines.append(
                Line(
                    point,
                    LineType.From,
                    parse_point_or_label(tokens[2]),
                    parse_point_or_label(tokens[4]),
                )
            )
        elif "between" in tokens:
            lines.append(
                Line(
                    point,
                    LineType.Between,
                    parse_point_or_label(tokens[3]),
                    parse_point_or_label(tokens[5]),
                )
            )
    return lines


def decidable(param, point_map):
    return (type(param) == str and param in point_map) or type(param) == tuple


def decide(param, point_map):
    return point_map[param] if param in point_map else param


def evaluate(line, point_map):
    a = decide(line.param_a, point_map)
    b = decide(line.param_b, point_map)
    val = None
    if line.line_type == LineType.From:
        val = (a[0] + b[0], a[1] + b[1])
    elif line.line_type == LineType.Between:
        val = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    return val


def extrapolate(line, point_map):
    p = point_map[line.point]
    if decidable(line.param_a, point_map):
        a = decide(line.param_a, point_map)
        if line.line_type == LineType.From:
            point_map[line.param_b] = (p[0] - a[0], p[1] - a[1])
        elif line.line_type == LineType.Between:
            point_map[line.param_b] = (p[0] + (p[0] - a[0]), p[1] + (p[1] - a[1]))
    elif decidable(line.param_b, point_map):
        b = decide(line.param_b, point_map)
        if line.line_type == LineType.Between:
            point_map[line.param_a] = (p[0] - (b[0] - p[0]), p[1] - (b[1] - p[1]))


def populate_map(lines):
    point_map = dict()
    for l in lines:
        if l.line_type == LineType.At:
            point_map[l.point] = l.param_a
    movement = True
    while movement:
        movement = False
        for l in lines:
            if l.line_type in (LineType.From, LineType.Between):
                if (
                    decidable(l.param_a, point_map)
                    and decidable(l.param_b, point_map)
                    and l.point not in point_map
                ):
                    point_map[l.point] = evaluate(l, point_map)
                    movement = True
                elif l.point in point_map and (
                    (
                        decidable(l.param_a, point_map)
                        and type(l.param_b) == str
                        and l.param_b not in point_map
                    )
                    or (
                        decidable(l.param_b, point_map)
                        and type(l.param_a) == str
                        and l.param_a not in point_map
                    )
                ):
                    log.debug(f"Extrapolating {l}")
                    extrapolate(l, point_map)
                    movement = True
    return point_map


def part1(in_data, test=False):
    lines = parse_data(in_data)
    point_map = populate_map(lines)
    final_point = point_map["SHOVEL"]
    return f"{final_point[0]},{final_point[1]}"


def line_to_numpy(line, order_map, total_len):
    left_x = [0 for x in range(total_len)]
    left_y = [0 for x in range(total_len)]
    right_x = 0
    right_y = 0
    if line.line_type == LineType.At:
        left_x[order_map[line.point]] = 1
        left_y[order_map[line.point]] = 1
        right_x = line.param_a[0]
        right_y = line.param_a[1]
    elif line.line_type == LineType.From:
        left_x[order_map[line.point]] = 1
        left_x[order_map[line.param_b]] = -1
        left_y[order_map[line.point]] = 1
        left_y[order_map[line.param_b]] = -1
        right_x = line.param_a[0]
        right_y = line.param_a[1]
    elif line.line_type == LineType.Between:
        left_x[order_map[line.point]] = -2
        left_x[order_map[line.param_a]] = 1
        left_x[order_map[line.param_b]] = 1
        left_y[order_map[line.point]] = -2
        left_y[order_map[line.param_a]] = 1
        left_y[order_map[line.param_b]] = 1
        right_x = 0
        right_y = 0
    return left_x, left_y, right_x, right_y


def part2(in_data, test=False):
    lines = parse_data(in_data)
    points = set()
    for l in lines:
        points.add(l.point)
        if type(l.param_a) == str:
            points.add(l.param_a)
        if type(l.param_b) == str:
            points.add(l.param_b)
    order = list(points)  # any order will do
    order_map = {order[i]: i for i in range(len(order))}
    total_len = len(order_map)
    left_x = list()
    right_x = list()
    left_y = list()
    right_y = list()
    for line in lines:
        lx, ly, rx, ry = line_to_numpy(line, order_map, total_len)
        left_x.append(lx)
        left_y.append(ly)
        right_x.append(rx)
        right_y.append(ry)
    np_left_x = np.array(left_x)
    np_left_y = np.array(left_y)
    np_right_x = np.array(right_x)
    np_right_y = np.array(right_y)
    x, residuals_x, rank_x, s_x = np.linalg.lstsq(np_left_x, np_right_x)
    y, residuals_y, rank_y, s_y = np.linalg.lstsq(np_left_y, np_right_y)
    index = [i for i in range(len(order)) if order[i] == "X"]
    # final_point = point_map["X"]
    return f"{int(x[index][0])},{int(y[index][0])}"
