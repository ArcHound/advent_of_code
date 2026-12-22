import datetime

# vim: nomodeline
import json
from unittest.mock import patch, mock_open
import pytest

from aoc_lib.vector3d import *


def test_v_add():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 1, -1), "b": (4, -2, 1)},
            "output": (4, -1, 0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_add(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_diff():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 1, 5), "b": (4, -2, 5)},
            "output": (-4, 3, 0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_diff(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_abs_val():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 1, 0)},
            "output": 1,
            "ex": None,
        },
        {
            "label": "neg",
            "input": {"a": (0, -1, 0)},
            "output": 1,
            "ex": None,
        },
        {
            "label": "combo",
            "input": {"a": (4, -2, 0)},
            "output": 6,
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_abs_val(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_const_mult():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 1, 0), "c": 3},
            "output": (0, 3, 0),
            "ex": None,
        },
        {
            "label": "neg",
            "input": {"a": (0, 4, 0), "c": -1},
            "output": (0, -4, 0),
            "ex": None,
        },
        {
            "label": "combo",
            "input": {"a": (4, -2, 0), "c": -2},
            "output": (-8, 4, 0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_const_mult(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_abs():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 1, 0)},
            "output": (0, 1, 0),
            "ex": None,
        },
        {
            "label": "neg",
            "input": {"a": (0, -1, 0)},
            "output": (0, 1, 0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_abs(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_one():
    cases = [
        {
            "label": "simple",
            "input": {"a": (0, 4, 0)},
            "output": (1.0, 1.0, 1.0),
            "ex": None,
        },
        {
            "label": "neg",
            "input": {"a": (-2, -4, -2)},
            "output": (-1.0, -1.0, -1.0),
            "ex": None,
        },
        {
            "label": "combo",
            "input": {"a": (-2, 4, 0)},
            "output": (-1.0, 1.0, 1.0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_one(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_v_cp_sign():
    cases = [
        {
            "label": "simple",
            "input": {"vec": (0, 4, 0), "sign": (1, 1, 1)},
            "output": (0, 4, 0),
            "ex": None,
        },
        {
            "label": "neg",
            "input": {"vec": (-2, -4, 0), "sign": (1, -1, 1)},
            "output": (2, -4, 0),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = v_cp_sign(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_rotate_point():
    cases = [
        {
            "label": "x,90 full",
            "input": {"point": (1, 2, 3), "axis": 0, "angle": 90},
            "output": (1, -3, 2),
            "ex": None,
        },
        {
            "label": "x,180 full",
            "input": {"point": (1, 2, 3), "axis": 0, "angle": 180},
            "output": (1, -2, -3),
            "ex": None,
        },
        {
            "label": "x,270 full",
            "input": {"point": (1, 2, 3), "axis": 0, "angle": 270},
            "output": (1, 3, -2),
            "ex": None,
        },
        {
            "label": "y,90 full",
            "input": {"point": (1, 2, 3), "axis": 1, "angle": 90},
            "output": (3, 2, -1),
            "ex": None,
        },
        {
            "label": "y,180 full",
            "input": {"point": (1, 2, 3), "axis": 1, "angle": 180},
            "output": (-1, 2, -3),
            "ex": None,
        },
        {
            "label": "y,270 full",
            "input": {"point": (1, 2, 3), "axis": 1, "angle": 270},
            "output": (-3, 2, 1),
            "ex": None,
        },
        {
            "label": "z,90 full",
            "input": {"point": (1, 2, 3), "axis": 2, "angle": 90},
            "output": (-2, 1, 3),
            "ex": None,
        },
        {
            "label": "z,180 full",
            "input": {"point": (1, 2, 3), "axis": 2, "angle": 180},
            "output": (-1, -2, 3),
            "ex": None,
        },
        {
            "label": "z,270 full",
            "input": {"point": (1, 2, 3), "axis": 2, "angle": 270},
            "output": (2, -1, 3),
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = rotate_point(**case["input"])
            assert output == case["output"], "case '{}', output: exp {}, got {}".format(
                case["label"], case["output"], output
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


def test_get_all_cube_rotations():
    cases = [
        {
            "label": "simple",
            "input": {"point": (1, 2, 3)},
            "output": [
                Point3d(x=1, y=2, z=3),
                Point3d(x=-2, y=1, z=3),
                Point3d(x=-1, y=-2, z=3),
                Point3d(x=2, y=-1, z=3),
                Point3d(x=1, y=-3, z=2),
                Point3d(x=1, y=-3, z=2),
                Point3d(x=3, y=1, z=2),
                Point3d(x=1, y=-3, z=2),
                Point3d(x=-1, y=3, z=2),
                Point3d(x=1, y=-3, z=2),
                Point3d(x=-3, y=-1, z=2),
                Point3d(x=1, y=-2, z=-3),
                Point3d(x=1, y=-2, z=-3),
                Point3d(x=2, y=1, z=-3),
                Point3d(x=1, y=-2, z=-3),
                Point3d(x=-1, y=2, z=-3),
                Point3d(x=1, y=-2, z=-3),
                Point3d(x=-2, y=-1, z=-3),
                Point3d(x=1, y=3, z=-2),
                Point3d(x=1, y=3, z=-2),
                Point3d(x=-3, y=1, z=-2),
                Point3d(x=1, y=3, z=-2),
                Point3d(x=-1, y=-3, z=-2),
                Point3d(x=1, y=3, z=-2),
                Point3d(x=3, y=-1, z=-2),
                Point3d(x=3, y=2, z=-1),
                Point3d(x=3, y=2, z=-1),
                Point3d(x=-2, y=3, z=-1),
                Point3d(x=3, y=2, z=-1),
                Point3d(x=-3, y=-2, z=-1),
                Point3d(x=3, y=2, z=-1),
                Point3d(x=2, y=-3, z=-1),
                Point3d(x=-3, y=2, z=1),
                Point3d(x=-3, y=2, z=1),
                Point3d(x=-2, y=-3, z=1),
                Point3d(x=-3, y=2, z=1),
                Point3d(x=3, y=-2, z=1),
                Point3d(x=-3, y=2, z=1),
                Point3d(x=2, y=3, z=1),
            ],
            "ex": None,
        },
    ]
    for case in cases:
        try:
            output = get_all_cube_rotations(**case["input"])
            assert set(output) == set(case["output"]), (
                "case '{}', output: exp {}, got {}".format(
                    case["label"], case["output"], output
                )
            )
        except Exception as e:
            assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
                case["label"], case["ex"], type(e)
            )


# def test_v_nearbycube():
#     cases = [
#         {
#             "label": "simple",
#             "input": {"a": (0, 0), "b": (1, 0)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "neg",
#             "input": {"a": (0, 0), "b": (-1, 0)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "diag",
#             "input": {"a": (0, 0), "b": (-1, 1)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "far",
#             "input": {"a": (0, 0), "b": (2, 1)},
#             "output": False,
#             "ex": None,
#         },
#     ]
#     for case in cases:
#         try:
#             output = v_nearbycube(**case["input"])
#             assert output == case["output"], "case '{}', output: exp {}, got {}".format(
#                 case["label"], case["output"], output
#             )
#         except Exception as e:
#             assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
#                 case["label"], case["ex"], type(e)
#             )
#
#
# def test_v_nearbysquare():
#     cases = [
#         {
#             "label": "simple",
#             "input": {"a": (0, 0), "b": (1, 0)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "neg",
#             "input": {"a": (0, 0), "b": (-1, 0)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "diag",
#             "input": {"a": (0, 0), "b": (-1, 1)},
#             "output": True,
#             "ex": None,
#         },
#         {
#             "label": "far",
#             "input": {"a": (0, 0), "b": (2, 1)},
#             "output": False,
#             "ex": None,
#         },
#     ]
#     for case in cases:
#         try:
#             output = v_nearbysquare(**case["input"])
#             assert output == case["output"], "case '{}', output: exp {}, got {}".format(
#                 case["label"], case["output"], output
#             )
#         except Exception as e:
#             assert type(e) == case["ex"], "case '{}', ex: exp {}, got {}".format(
#                 case["label"], case["ex"], type(e)
#             )
