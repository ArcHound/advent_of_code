# 2021-04

import logging

log = logging.getLogger("aoc_logger")


class Board:
    def __init__(self, nums):
        self.orig = list(nums)
        self.nums = {nums[i]: i for i in range(len(nums))}
        self.vals = [False for n in self.nums]
        self.solved = False

    def __repr__(self):
        result = "Board:\n"
        for i in range(5):
            for j in range(5):
                checked = "#" if self.vals[self.nums[self.orig[i * 5 + j]]] else "."
                val = str(self.orig[i * 5 + j]).rjust(3)
                result += f" {val}{checked} "
            result += "\n"
        return result

    def cross(self, num):
        if num in self.nums:
            self.vals[self.nums[num]] = True

    #  0  1  2  3  4
    #  5  6  7  8  9
    # 10 11 12 13 14
    # 15 16 17 18 19
    # 20 21 22 23 24
    @classmethod
    def rows_and_cols(cls):
        return [
            [0, 1, 2, 3, 4],
            [5, 6, 7, 8, 9],
            [10, 11, 12, 13, 14],
            [15, 16, 17, 18, 19],
            [20, 21, 22, 23, 24],
            [0, 5, 10, 15, 20],
            [1, 6, 11, 16, 21],
            [2, 7, 12, 17, 22],
            [3, 8, 13, 18, 23],
            [4, 9, 14, 19, 24],
        ]

    def is_bingo_single(self, pattern):
        return all([self.vals[p] for p in pattern])

    def is_bingo_patterns(self, patterns):
        result = self.solved or any(
            [self.is_bingo_single(pattern) for pattern in patterns]
        )
        if result:
            self.solved = True
        return result

    def is_solved(self):
        return self.solved

    def score(self):
        return sum([self.orig[i] for i in range(25) if not self.vals[i]])


def parse_data(in_data):
    numbers = list()
    boards = list()
    counter = 0
    buf = list()
    for line in in_data.splitlines():
        if counter == 0:
            numbers = [int(x) for x in line.strip().split(",")]
            counter += 1
        else:
            vals = [x for x in line.strip().split(" ") if x != ""]
            vals = [int(x) for x in vals]
            buf += vals
            if len(buf) == 25:
                boards.append(Board(buf))
                buf = list()
    return numbers, boards


def part1(in_data, test=False):
    numbers, boards = parse_data(in_data)
    result = -1
    for n in numbers:
        log.debug(f"Number: {n}")
        for b in boards:
            b.cross(n)
            if b.is_bingo_patterns(Board.rows_and_cols()):
                result = b.score() * n
                break
        if result != -1:
            break
        for b in boards:
            log.debug(b)
        log.debug("----------------")
    return result


def part2(in_data, test=False):
    numbers, boards = parse_data(in_data)
    result = -1
    for n in numbers:
        log.debug(f"Number: {n}")
        for b in boards:
            if b.is_solved():
                continue
            b.cross(n)
            if b.is_bingo_patterns(Board.rows_and_cols()):
                result = b.score() * n
        for b in boards:
            log.debug(b)
        log.debug("----------------")
    return result
