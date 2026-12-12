# 2021-21

import logging

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    positions = dict()
    for line in in_data.splitlines():
        tokens = line.strip().split(" ")
        positions[int(tokens[1]) - 1] = int(tokens[4])
    return positions


def part1(in_data, test=False):
    positions = parse_data(in_data)
    score = {0: 0, 1: 0}
    counter = 0
    rolls = [1, 2, 3]
    while score[0] < 1000 and score[1] < 1000:
        turn = counter % 2
        positions[turn] = ((positions[turn] + sum(rolls) - 1) % 10) + 1
        score[turn] += positions[turn]
        counter += 1
        rolls = [(((x - 1) + 3) % 100) + 1 for x in rolls]
    final = 0
    log.debug(score)
    log.debug(counter)
    if score[0] >= 1000:
        final = score[1] * counter * 3
    else:
        final = score[0] * counter * 3
    return final


def part2(in_data, test=False):
    positions = parse_data(in_data)
    # trick would be to represent 27 positions in a move by their 6 results
    transfers = {3: 1, 4: 3, 5: 6, 6: 7, 7: 6, 8: 3, 9: 1}
    # hope that's enough
    wins = {0: 0, 1: 0}
    queue = [((positions[0], 0, positions[1], 0, 0), 1)]
    max_score = 0
    while len(queue) > 0:
        position, universes = queue.pop(0)
        if position[1] > max_score:
            max_score = position[1]
            log.debug(max_score)
        if position[3] > max_score:
            max_score = position[3]
            log.debug(max_score)
        if position[1] >= 21:
            wins[0] += universes
            continue
        elif position[3] >= 21:
            wins[1] += universes
            continue
        turn = position[4]
        moves = list()
        for v in transfers:
            if turn % 2 == 0:
                new_pos = ((position[0] + v - 1) % 10) + 1
                moves.append(
                    (
                        (
                            new_pos,
                            position[1] + new_pos,
                            position[2],
                            position[3],
                            turn + 1,
                        ),
                        universes * transfers[v],
                    )
                )
            elif turn % 2 == 1:
                new_pos = ((position[2] + v - 1) % 10) + 1
                moves.append(
                    (
                        (
                            position[0],
                            position[1],
                            new_pos,
                            position[3] + new_pos,
                            turn + 1,
                        ),
                        universes * transfers[v],
                    )
                )
        seen_moves = list()
        for i in range(len(queue)):
            p, u = queue[i]
            for j in range(len(moves)):
                pm, um = moves[j]
                if p == pm and j not in seen_moves:
                    queue[i] = (p, u + um)
                    seen_moves.append(j)
        for j in range(len(moves)):
            if j not in seen_moves:
                queue.append(moves[j])
    final = max(wins[0], wins[1])
    return final
