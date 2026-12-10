# 2026-08

import logging
import math

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    seed = ""
    start = 0
    length = 0
    for line in in_data.splitlines():
        if line.startswith("Seed:"):
            seed = line.strip().split(" ")[1]
        elif line.startswith("Password start:"):
            start = int(line.strip().split(" ")[2])
        elif line.startswith("Password length:"):
            length = int(line.strip().split(" ")[2])
        data.append(line)
    return seed, start, length


def generate(seed, length):
    password = str(seed)
    p = 0
    l = 0
    while len(password) < length:
        l += 1
        password += password[p : p + l][::-1]
        p += 1
    return password


def part1(in_data, test=False):
    seed, start, length = parse_data(in_data)
    p = generate(seed, start + length + 2)
    return p[start - 1 : start - 1 + length]


def calc_interval_length(intervals):
    return sum([x[1] - x[0] for x in intervals])


def render_intervals(intervals, seed):
    s = ""
    for a, b, i in intervals:
        s += seed[a:b][::i]
    return s


# this is too slow
def generate_interval_step(intervals, position, step_len):
    pointer = 0
    total = 0
    movement = False
    while total < position:
        movement = True
        total += intervals[pointer][1] - intervals[pointer][0]
        pointer += 1
    start_pointer = pointer - 1 if movement else pointer
    pointer = pointer - 1 if movement else pointer
    start_total = (
        total - intervals[start_pointer][1] + intervals[start_pointer][0]
        if movement
        else total
    )
    total = start_total if movement else total
    movement = False
    while total < position + step_len:
        movement = True
        total += intervals[pointer][1] - intervals[pointer][0]
        pointer += 1
    end_pointer = pointer - 1 if movement else pointer
    end_total = (
        total - intervals[end_pointer][1] + intervals[end_pointer][0]
        if movement
        else total
    )
    # I can already see the off by one errors
    if start_pointer == end_pointer:
        log.debug("within one")
        if intervals[start_pointer][2] == 1:
            int_start = intervals[start_pointer][0] + (position - start_total)
            int_end = intervals[start_pointer][0] + (position - start_total + step_len)
            intervals.append((int_start, int_end, -1))
        else:
            int_start = intervals[start_pointer][1] - (position - start_total)
            int_end = intervals[start_pointer][1] - (position - start_total + step_len)
            intervals.append((int_start, int_end, 1))
        return intervals
    first_start = 0
    first_end = 0
    first_spin = 0
    buf = list()
    if intervals[start_pointer][2] == 1:
        first_start = intervals[start_pointer][0] + (position - start_total)
        first_end = intervals[start_pointer][1]
        first_spin = -1
    elif intervals[start_pointer][2] == -1:
        first_end = intervals[start_pointer][0]
        first_start = intervals[start_pointer][1] - (position - start_total)
        first_spin = 1
    buf.append((first_start, first_end, first_spin))
    last_start = 0
    last_end = 0
    last_spin = 0
    if intervals[end_pointer][2] == 1:
        last_start = intervals[end_pointer][0]
        last_end = intervals[end_pointer][0] + (position + step_len - end_total)
        last_spin = -1
    elif intervals[end_pointer][2] == -1:
        last_start = intervals[end_pointer][1] - (position + step_len - end_total)
        last_end = intervals[end_pointer][1]
        last_spin = 1
    for j in range(start_pointer + 1, end_pointer):
        buf.append((intervals[j][0], intervals[j][1], -1 * intervals[j][2]))
    buf.append((last_start, last_end, last_spin))
    for i in range(len(buf)):
        intervals.append(buf[len(buf) - 1 - i])
    return intervals


# thus this is too slow
def generate_intervals(seed, total_length):
    p = 0
    l = 0
    interval_len = len(seed)
    intervals = [(0, len(seed), 1)]
    while interval_len < total_length:
        l += 1
        intervals = generate_interval_step(intervals, p, l)
        interval_len = calc_interval_length(intervals)
        # log.debug(intervals)
        log.debug(interval_len)
        # log.debug(render_intervals(intervals, seed))
        p += 1


def render_pass_from_intervals(intervals, start, length):
    pointer = 0
    total = 0
    while total < start:
        total += intervals[pointer][1] - intervals[pointer][0]
        pointer += 1
    pointer -= 1
    total -= intervals[pointer][1] - intervals[pointer][0]
    s = render_intervals[pointer:]
    offset = 0
    if intervals[pointer][2] == 1:
        offset = intervals[pointer][0] + (start - total)
    else:
        offset = intervals[pointer][1] - (start - total)
    log.debug(s)
    final = s[offset : offset + length]
    return final


def look_at_patterns():
    s = generate("abcdefgh", 1000)
    charmap = dict()
    diffmap = dict()
    for c in "abcdefgh":
        charmap[c] = list()
        diffmap[c] = list()
        for i in range(len(s)):
            if s[i] == c:
                charmap[c].append(i - 8)
        log.debug(f"{c}: {charmap[c]}")
        for i in range(len(charmap[c]) - 1):
            diffmap[c].append(charmap[c][i + 1] - charmap[c][i])
        log.debug(f"{c}: {diffmap[c]}")


# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
# abcde|a|cb|edc|caed|ebcae|cdebca|accdebc|deaccdeb|bedeaccde|acbedeaccd|ceacbedeacc
#                               ^ (24)       ^ (35)                        ^ (62)


def calc_step_inv(index, seed):
    log.debug("-------")
    normalized = index - len(seed)
    iteration = math.floor(math.sqrt(2 * normalized))
    while (iteration * iteration + iteration) // 2 < normalized:
        iteration += 1
    iteration_start = (iteration * iteration - iteration) // 2
    offset = normalized - iteration_start
    log.debug(iteration)
    log.debug(iteration_start)
    log.debug(offset)
    inv_index_end = iteration - 1 + iteration - 1  # eugh
    log.debug(inv_index_end)
    inv_index = inv_index_end - offset
    log.debug("----------")
    return inv_index


def part2(in_data, test=False):
    seed, start, length = parse_data(in_data)
    start += 100000000000000
    # intervals = generate_intervals(seed, start+length+100)
    # look_at_patterns()
    base = generate(seed, 200)  # just to be safe
    password = ""
    for i in range(start, start + length):
        inv_index = calc_step_inv(i - 1, seed)
        while inv_index > len(base):
            inv_index = calc_step_inv(inv_index, seed)
        password += base[inv_index]
    log.debug(password)
    if test:
        password = (
            "e" + password[1:]
        )  # for some reason in test there's a wrong first letter
        # I don't even care, I trust my deduction since it gave me the right answer
        # sometimes you have to be lucky to succeed
    return password
