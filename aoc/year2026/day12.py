# 2026-12

import logging
import typing
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass
from aoc_lib.map2d import Map2d

log = logging.getLogger("aoc_logger")


@dataclass
class Room:
    name: str
    mundane: Map2d
    recurse: Map2d

    def __repr__(self):
        buf = f'Room "{self.name}":\n'
        buf += "\n"
        buf += self.recurse.debug_draw()
        buf += "\n"
        buf += self.mundane.debug_draw()
        buf += "\n"
        return buf


def parse_data(in_data):
    rooms = list()
    room_name = None
    mun_room = ""
    rec_room = ""
    for line in in_data.splitlines():
        if line.startswith("Room"):
            if room_name is not None:
                room = Room(
                    room_name, Map2d.from_lines(mun_room), Map2d.from_lines(rec_room)
                )
                rooms.append(room)
                mun_room = ""
                rec_room = ""
            room_name = line.strip().split('"')[1]
        elif "." in line or "#" in line:
            mun_room += line.strip() + "\n"
        elif line.strip() != "":
            rec_room += line.strip() + "\n"
    room = Room(room_name, Map2d.from_lines(mun_room), Map2d.from_lines(rec_room))
    rooms.append(room)
    return rooms


T = typing.TypeVar("T")


def bfs(
    start: T,
    is_done: Callable[[T], bool],
    legal_moves: Callable[[T], [tuple[T, int]]],
    sort: bool = False,
    break_first=True,
):
    """Breadth-First Search to find a shortest path
    start is a position,
    is_done evaluates a position to determine if it's the goal,
    legal_moves returns legal moves from that position and their costs
    sort if queue should be sorted by steps (e.g. when some steps are cheaper)
    final_position to store the last position for retrieval
    """
    queue = deque([(start, 0)])
    seen = {start}
    result = -1
    final_position = None
    while len(queue) > 0:
        p, s = queue.popleft()
        log.debug((p, s))
        if result != -1 and result <= s:
            continue
        if is_done(p):
            if break_first:
                result = s
                final_position = p
                break
            else:
                if result == -1 or s < result:
                    result = s
                    final_position = p
                    continue
        moves = legal_moves(p)
        for m, c in moves:
            if m not in seen:
                seen.add(m)
                queue.append((m, s + c))
        if sort:
            queue = deque(sorted(list(queue), key=lambda x: x[1]))
    return result, final_position


def part1(in_data, test=False):
    rooms = parse_data(in_data)
    expansions = 8  # need like 9
    room_map = {x.name: x for x in rooms}
    room_cost_levels = {x: list() for x in room_map}
    x_len, y_len = rooms[0].mundane.bounds[1]
    log.debug((x_len, y_len))
    p_x = x_len // 2
    p_y = y_len // 2
    points = {"L": (0, p_y), "R": (p_x * 2, p_y), "U": (p_x, 0), "D": (p_x, p_y * 2)}
    directions = ["LU", "LR", "DL", "DU", "RU", "DR"]
    neighbor_directions = {(0, -1): "U", (0, 1): "D", (-1, 0): "L", (1, 0): "R"}
    inv_dir = {"U": "D", "L": "R", "R": "L", "D": "U"}
    direction_map = {x: (points[x[0]], points[x[1]]) for x in directions}
    log.debug(direction_map)
    for room in rooms:
        log.debug(room)
        costs = dict()
        for direction in directions:
            room.mundane.flood(points[direction[0]])
            val = room.mundane.get_flooded_point(points[direction[1]])
            costs[direction] = val
            room.mundane.clear_flood()
        room_cost_levels[room.name].append(costs)
    log.debug(room_cost_levels)
    for exp in range(1, expansions + 2):
        for room in rooms:
            log.debug(room)
            costs = dict()
            for direction in directions:
                log.debug(direction)

                # position is point and arrival direction
                # start with point[x], x where x=direction[0]
                def is_done(position):
                    return position[0] == points[direction[1]]

                def legal_moves(position):
                    moves = list()
                    neighbors = room.recurse.nearby_points(position[0])
                    # log.debug("----------------")
                    # log.debug(position)
                    # log.debug(room.recurse.get_point(position[0]))
                    for n in neighbors:
                        # check direction
                        ndir = neighbor_directions[
                            (n[0] - position[0][0], n[1] - position[0][1])
                        ]
                        move_dir = "".join(sorted(position[1] + ndir))
                        if move_dir not in directions:
                            continue
                        # check cost
                        cost = room_cost_levels[room.recurse.get_point(position[0])][
                            exp - 1
                        ][move_dir]
                        # add if reachable
                        if cost != -1:
                            moves.append(
                                ((n, inv_dir[ndir]), cost + 1)
                            )  # one step to connect rooms
                    # log.debug(moves)
                    # log.debug("----------------")
                    return moves

                dir_cost, final_position = bfs(
                    (points[direction[0]], direction[0]),
                    is_done,
                    legal_moves,
                    sort=False,
                    break_first=False,
                )
                # log.debug(final_position)
                norm_dir = "".join(sorted(direction))
                # cross the last room
                if dir_cost != -1:
                    approach = "".join(sorted([final_position[1], direction[1]]))
                    fin_cost = room_cost_levels[
                        room.recurse.get_point(final_position[0])
                    ][exp - 1][approach]
                    costs[norm_dir] = dir_cost + fin_cost if fin_cost != -1 else -1
                else:
                    costs[norm_dir] = -1
                # log.debug("============================")
            room_cost_levels[room.name].append(costs)
            # log.debug("RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR")
    log.debug(room_cost_levels)
    return room_cost_levels["T"][exp]["LR"]


def part2(in_data, test=False):
    data = parse_data(in_data)
    return "part2 output 2026-12"
