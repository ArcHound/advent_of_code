# test 2026-03
# vim: nomodeline

import pytest

from aoc.year2026.day03 import part1, part2

simple_test = """#.#.#
.....
#.#.#
.....
#.#.#
"""


def test_part1():
    cases = [
        {
            "label": "simple",
            "input": {
                "in_data": simple_test,
                "test": True,
            },
            "output": "5",
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = part1(**case["input"])
            assert str(output) == str(case["output"]), (
                "case '{}', output: exp {}, got {}".format(
                    case["label"], case["output"], output
                )
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


test2 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

test3 = """#######
#######
#######
#######
#######
#######
#######
"""


def test_part2():
    cases = [
        {
            "label": "simple",
            "input": {
                "in_data": test2,
                "test": True,
            },
            "output": "6",
            "ex": None,
        },
        {
            "label": "full",
            "input": {
                "in_data": test3,
                "test": True,
            },
            "output": "196",
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = part2(**case["input"])
            assert str(output) == str(case["output"]), (
                "case '{}', output: exp {}, got {}".format(
                    case["label"], case["output"], output
                )
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )
