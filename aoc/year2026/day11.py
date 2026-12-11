# 2026-11

import logging
from dataclasses import dataclass
from tqdm import tqdm
from aoc_lib.interval import Interval

log = logging.getLogger("aoc_logger")


@dataclass
class Instruction:
    op_left: str
    op_right: str
    op: str
    if_present: bool
    if_op: bool
    if_left: str
    if_right: str

    def __repr__(self):
        result = f"acc = {self.op_left} {self.op} {self.op_right}"
        if self.if_present:
            result += f" if {self.if_left} {self.if_op} {self.if_right}"
        return result

    def unpack(self, start, val):
        return start if val == "acc" else int(val)

    def evaluate_if(self, start):
        result = None
        param_a = self.unpack(start, self.if_left)
        param_b = self.unpack(start, self.if_right)
        if self.if_op == ">":
            result = param_a > param_b
        elif self.if_op == "<":
            result = param_a < param_b
        return result

    def evaluate(self, start):
        result = start
        if (self.if_present and self.evaluate_if(start)) or not self.if_present:
            param_a = self.unpack(start, self.op_left)
            param_b = self.unpack(start, self.op_right)
            if self.op == "+":
                result = param_a + param_b
            elif self.op == "-":
                result = param_a - param_b
        return result

    def evaluate_inv(self, end):
        pre_result = 0
        results = list()
        if self.op == "-":
            pre_result = self.unpack(end, self.op_left) - end
        elif self.op == "+":
            pre_result = end - self.unpack(end, self.op_right)
        if not self.if_present:
            results.append(pre_result)
        else:
            if self.evaluate_if(pre_result):
                results.append(pre_result)
            if not self.evaluate_if(end):
                results.append(end)
        return results


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        if not line.startswith("acc"):
            continue
        tokens = line.strip().split(" ")
        op_l = tokens[2]
        op = tokens[3]
        op_r = tokens[4]
        if_present = False
        if_l = None
        if_r = None
        if_op = None
        if "if" in tokens:
            if_present = True
            if_l = tokens[6]
            if_op = tokens[7]
            if_r = tokens[8]
        data.append(
            Instruction(
                op_left=op_l,
                op_right=op_r,
                op=op,
                if_present=if_present,
                if_left=if_l,
                if_right=if_r,
                if_op=if_op,
            )
        )
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    log.debug(data)
    val = 2026
    for inst in data:
        val = inst.evaluate(val)
        log.debug(val)
    return val


def count_overlaps(intervals):
    joined = list()
    joining = None
    ordered = sorted(intervals, key=lambda x: (x.start, x.end))
    for interval in ordered:
        if joining is None:
            joining = interval
        elif Interval.overlap(joining, interval):
            a1 = joining.start
            b1 = joining.end
            a2 = interval.start
            b2 = interval.end
            if a2 - a1 > 0:
                joined.append(Interval(a1, a2, joining.label))
            if a1 == a2:
                pass
            if b1 - a2 > 0 and b2 - b1 > 0:
                joined.append(Interval(a2, b1, joining.label + interval.label))
                joining = Interval(b1, b2, interval.label)
            if b1 - a2 > 0 and b1 == b2:
                joined.append(Interval(a2, b1, joining.label + interval.label))
                joining = None
            if b1 - a2 > 0 and b2 - b1 < 0:
                joined.append(Interval(a2, b2, joining.label + interval.label))
                joining = Interval(b2, b1, joining.label)
        else:
            if joining is not None:
                joined.append(joining)
            joining = interval
    if joining is not None:
        joined.append(joining)
    return joined


def part2(in_data, test=False):
    data = parse_data(in_data)
    # not the wae
    # vals = {2026}
    # for i in tqdm(range(len(data))):
    #     inst = data[len(data)-i-1]
    #     new_vals = set()
    #     for val in vals:
    #         for new_val in inst.evaluate_inv(val):
    #             new_vals.add(val)
    #     vals = new_vals
    # return len(vals)
    intervals = [Interval(float("-inf"), float("inf"), 1)]
    for inst in data:
        new_intervals = list()
        log.debug(inst)
        if inst.if_present:
            for interval in intervals:
                l = interval.label
                log.debug(interval)
                if inst.evaluate_if(interval.start) == inst.evaluate_if(
                    interval.end - 1
                ):
                    log.debug("equal")
                    if inst.evaluate_if(interval.start):
                        a = inst.evaluate(interval.start)
                        b = inst.evaluate(interval.end - 1)
                        if b >= a:
                            new_intervals.append(Interval(a, b + 1, l))
                        else:
                            new_intervals.append(Interval(b, a + 1, l))
                    else:
                        new_intervals.append(interval)
                else:
                    log.debug("different")
                    c = int(inst.if_right)
                    if inst.if_op == "<":
                        new_intervals.append(Interval(c, interval.end, l))
                        a = inst.evaluate(interval.start)
                        log.debug(c - 1)
                        c2 = inst.evaluate(c - 1)
                        log.debug(c2)
                        if a < c2:
                            new_intervals.append(Interval(a, c2 + 1, l))
                        elif c2 < a:
                            new_intervals.append(
                                Interval(c2, a + 1, l)
                            )  # other inclusion
                    else:
                        new_intervals.append(Interval(interval.start, c + 1, l))
                        c2 = inst.evaluate(c + 1)
                        b = inst.evaluate(interval.end)
                        if c2 < b:
                            new_intervals.append(Interval(c2, b, l))
                        elif b < c2:
                            new_intervals.append(Interval(b + 1, c2 + 1, l))
        else:
            for interval in intervals:
                a = inst.evaluate(interval.start)
                b = inst.evaluate(interval.end)
                l = interval.label
                if b >= a:
                    new_intervals.append(Interval(a, b, l))
                else:
                    new_intervals.append(Interval(b + 1, a + 1, l))
        log.debug("---------")
        for i in new_intervals:
            log.debug(i)
        log.debug("---------")
        intervals = count_overlaps(new_intervals)
        for i in intervals:
            log.debug(i)
        log.debug("=====================================")
    log.debug(intervals)
    total = [i.label for i in intervals if i.contains_val(2026)][0]
    return total


# (-inf, inf, 1)
# acc = acc + 48 if acc < 460
# (-inf, 459, 1), (460, inf, 1)
# (-inf, 507, 1), (460, inf, 1)
# (-inf, 459, 1), (460, 507, 2), (508, inf, 1)
# acc = 1538 - acc
# (1079, inf, 1), (1078,1031,2), (-inf, 1030, 1)
# (-inf, 1030, 1), (1031,1078,2), (1079, inf, 1)
# acc = 2109 - acc if acc > 1055
# (-inf, 1030, 1), (1031,1055,2), (1056,1078,2), (1079, inf, 1)
# (-inf, 1030, 1), (1031, 1055, 2), (1053, 1031,2), (-inf, 1030, 1)
# (-inf, 1030, 2), (1031, 1053, 4), (1054, 1055,2)
# acc = acc + 513
# (-inf, 1543, 2), (1544, 1566, 4), (1567, 1568, 2)
# acc = acc + -8 if acc > 1554
# (-inf, 1543, 2), (1544, 1554, 4), (1555, 1566, 4), (1567, 1568, 2)
# (-inf, 1543, 2), (1544, 1554, 4), (1547, 1558, 4), (1559, 1560, 2)
# (-inf, 1543, 2), (1544, 1546, 4), (1547, 1554, 8), (1555, 1558, 4), (1559, 1560, 2)
# acc = 3937 - acc
# (2377, 2378, 2), (2379, 2382, 4), (2383, 2390, 8), (2391, 2393, 4), (2394, inf, 2)
# acc = 4773 - acc if acc > 2385
# (2377, 2378, 2), (2379, 2382, 4), (2383, 2385, 8), (2386, 2390, 8), (2391, 2393, 4), (2394, inf, 2)
# (2377, 2378, 2), (2379, 2382, 4), (2383, 2385, 8), (2383, 2387, 8), (2380, 2382, 4), (-inf, 2379, 2)
# (-inf, 2376, 2), (2377,2378,4), (2379,2379,6), (2380,2382,8), (2383,2385,16),(2386,2387,8)
# acc = acc + 1 if acc > 2380
# (-inf, 2376, 2), (2377,2378,4), (2379,2379,6), (2380, 2380,8), (2381,2382,8), (2383,2385,16), (2386,2387,8)
# (-inf, 2376, 2), (2377,2378,4), (2379,2379,6), (2380, 2380,8), (2382,2383,8), (2384,2386,16), (2387,2388,8)
# acc = 4765 - acc if acc < 2382
# (-inf, 2376, 2), (2377,2378,4), (2379,2379,6), (2380, 2380,8), (2382,2383,8), (2384,2386,16), (2387,2388,8)
# (2382,2383,8), (2384,2386,16), (2385,2385,8), (2386, 2386, 6), (2387,2388,8), (2387, 2388, 4), (2389, inf, 2)
# (2382,2383,8), (2384,2384,16), (2385,2385,24), (2386, 2386, 22), (2387,2388,12), (2389, inf, 2)
# acc = acc + -1 if acc < 2384
# (2382,2383,8), (2384,2384,16), (2385,2385,24), (2386, 2386, 22), (2387,2388,12), (2389, inf, 2)
# (2381,2382,8), (2384,2384,16), (2385,2385,24), (2386, 2386, 22), (2387,2388,12), (2389, inf, 2)
# acc = 4769 - acc if acc < 2385
# acc = acc + -359
