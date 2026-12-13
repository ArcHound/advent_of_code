# 2021-22

import logging
from dataclasses import dataclass, field
from aoc_lib.interval import Interval
from itertools import combinations
from tqdm import tqdm

log = logging.getLogger("aoc_logger")


# we're looking at intervals again
@dataclass
class Cuboid:
    x: Interval
    y: Interval
    z: Interval
    label: bool
    intersection: list = field(default_factory=list)

    def __repr__(self):
        return f"C: x=({self.x.start},{self.x.end - 1}), y=({self.y.start},{self.y.end - 1}), z=({self.z.start},{self.z.end - 1})"

    def __hash__(self):
        return (
            self.x.start,
            self.x.end,
            self.y.start,
            self.y.end,
            self.z.start,
            self.z.end,
        ).__hash__()

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.z == other.z

    # if there's an overlap in all three sections, there's an intersection
    @classmethod
    def overlap(cls, a, b):
        return (
            Interval.overlap(a.x, b.x)
            and Interval.overlap(a.y, b.y)
            and Interval.overlap(a.z, b.z)
        )

    # however, we need to trace cuboids so we have to break the rest into cuboids
    @classmethod
    def intersect_cuboids(cls, a, b):
        intersecting = None
        if a is None or b is None:
            return None, [a], [b]
        only_a = list()
        only_b = list()
        if not cls.overlap(a, b):
            only_a.append(a)
            only_b.append(b)
        else:
            int_x, only_a_x, only_b_x = Interval.intersection(a.x, b.x)
            int_y, only_a_y, only_b_y = Interval.intersection(a.y, b.y)
            int_z, only_a_z, only_b_z = Interval.intersection(a.z, b.z)
            intersecting = Cuboid(int_x, int_y, int_z, None)
            a_x = [int_x] + only_a_x
            a_y = [int_y] + only_a_y
            a_z = [int_z] + only_a_z
            for ax in a_x:
                for ay in a_y:
                    for az in a_z:
                        if ax != int_x or ay != int_y or az != int_z:
                            only_a.append(Cuboid(ax, ay, az, a.label))
            b_x = [int_x] + only_b_x
            b_y = [int_y] + only_b_y
            b_z = [int_z] + only_b_z
            for bx in b_x:
                for by in b_y:
                    for bz in b_z:
                        if bx != int_x or by != int_y or bz != int_z:
                            only_b.append(Cuboid(bx, by, bz, b.label))
        return intersecting, only_a, only_b


@dataclass
class Instruction:
    on: bool
    x: tuple
    y: tuple
    z: tuple

    def out_of_range(self, r):
        return (
            self.x[1] < -1 * r
            or self.x[0] > r
            or self.y[1] < -1 * r
            or self.y[0] > r
            or self.z[1] < -1 * r
            or self.z[0] > r
        )


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        tokens = line.strip().split(" ")
        kwargs = dict()
        kwargs["on"] = tokens[0] == "on"
        for v in tokens[1].split(","):
            label, body = v.split("=")
            start, end = body.split("..")
            kwargs[label] = (int(start), int(end))
        data.append(Instruction(**kwargs))
    return data


def part1(in_data, test=False):
    data = parse_data(in_data)
    on_pixels = set()
    for inst in data:
        # log.debug(inst)
        if inst.out_of_range(50):
            log.debug("big")
            continue
        for x in range(inst.x[0], inst.x[1] + 1):
            for y in range(inst.y[0], inst.y[1] + 1):
                for z in range(inst.z[0], inst.z[1] + 1):
                    if inst.on:
                        on_pixels.add((x, y, z))
                    elif (x, y, z) in on_pixels:
                        on_pixels.remove((x, y, z))
        log.debug(len(on_pixels))
    log.debug("done")
    return len(on_pixels)


def break_cubes_into_pieces(data):
    # this is my last resort
    # suffocation, no breathing
    on_pixels = list()
    on_pixels_set = set()
    count = 0
    for inst in tqdm(data):
        c = Cuboid(
            Interval(inst.x[0], inst.x[1] + 1),
            Interval(inst.y[0], inst.y[1] + 1),
            Interval(inst.z[0], inst.z[1] + 1),
            inst.on,
        )
        unused = [c]
        new_pixels = list()
        for a in on_pixels:
            new_unused = list()
            movement = True
            flag_a = False
            a_parts = [a]
            while movement:
                movement = False
                new_as = list()
                for a2 in a_parts:
                    for b in unused:
                        if Cuboid.overlap(a2, b):
                            movement = True
                            inter, only_a, only_b = Cuboid.intersect_cuboids(a2, b)
                            if inst.on:
                                flag_a = True
                                new_unused += only_b
                            else:
                                new_as += only_a  # I think there might be duplicates
                                new_unused += only_b
                        else:
                            new_unused.append(b)
                    unused = new_unused
                a_parts = new_as
            new_pixels += a_parts
            if flag_a:
                new_pixels.append(a)
            # new_new_pixels = list()
            # for i in range(len(new_pixels)):
            #     overlap = False
            #     a = new_pixels[i]
            #     for j in range(len(new_pixels)):
            #         b = new_pixels[j]
            #         if Cuboid.overlap(a,b):
            #             overlap = True
            #     if not overlap:
            #         new_new_pixels.append(a)
        if inst.on:
            new_pixels += unused
        on_pixels = new_pixels
        # if count in (16,17):
        #     for x in on_pixels:
        #         log.debug(x)
        #     log.debug(sum([c.x.length()*c.y.length()*c.z.length() for c in on_pixels]))
        #     log.debug(len(on_pixels_set))
        #     log.debug(c)
        #     log.debug("============================")
        count += 1
    total = sum([c.x.length() * c.y.length() * c.z.length() for c in on_pixels])
    return total


def count_cuboids(cuboids):
    return sum([c.x.length() * c.y.length() * c.z.length() for c in cuboids])


def part2(in_data, test=False):
    data = parse_data(in_data)
    cuboids = list()
    for inst in data:
        c = Cuboid(
            Interval(inst.x[0], inst.x[1] + 1),
            Interval(inst.y[0], inst.y[1] + 1),
            Interval(inst.z[0], inst.z[1] + 1),
            inst.on,
        )
        for cub in cuboids:
            if Cuboid.overlap(c, cub):
                cub.intersection.append(c)
        if inst.on:
            cuboids.append(c)
    total = 0
    for c in tqdm(cuboids):
        subtotal = count_cuboids([c])
        counter = 0
        # log.debug(c.intersection)
        # log.debug(subtotal)
        for i in range(len(c.intersection)):
            counter = (counter + 1) % 2
            for comb in combinations([x for x in range(len(c.intersection))], i + 1):
                intersection = c
                for j in comb:
                    inter, only_a, only_b = Cuboid.intersect_cuboids(
                        intersection, c.intersection[j]
                    )
                    intersection = inter
                subtotal += (1 if counter == 0 else -1) * (
                    count_cuboids([intersection]) if intersection is not None else 0
                )
        # log.debug(subtotal)
        total += subtotal
    return total
