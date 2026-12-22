import math
from collections import namedtuple


Point3d = namedtuple("Point3d", ["x", "y", "z"])


def v_add(a, b):
    return Point3d(a[0] + b[0], a[1] + b[1], a[2] + b[2])


def v_diff(a, b):
    return Point3d(a[0] - b[0], a[1] - b[1], a[2] - b[2])


def v_abs_val(a):
    return abs(a[0]) + abs(a[1]) + abs(a[2])


def v_const_mult(a, c):
    return Point3d(a[0] * c, a[1] * c, a[2] * c)


def v_abs(a):
    return Point3d(abs(a[0]), abs(a[1]), abs(a[2]))


def v_one(a):
    return Point3d(
        math.copysign(1, a[0]), math.copysign(1, a[1]), math.copysign(1, a[2])
    )


def v_cp_sign(vec, sign):
    return Point3d(
        math.copysign(vec[0], sign[0]),
        math.copysign(vec[1], sign[1]),
        math.copysign(vec[2], sign[2]),
    )


def v_touches_squares(a):
    return [
        Point3d(a[0] + 1, a[1], a[2]),
        Point3d(a[0] - 1, a[1], a[2]),
        Point3d(a[0], a[1] + 1, a[2]),
        Point3d(a[0], a[1] - 1, a[2]),
        Point3d(a[0], a[1], a[2] + 1),
        Point3d(a[0], a[1], a[2] - 1),
    ]


def distance(a: Point3d, b: Point3d):
    return math.sqrt(pow(a[0] - b[0], 2) + pow(a[1] - b[1], 2) + pow(a[2] - b[2], 2))


def distance_sq(a: Point3d, b: Point3d):
    return pow(a[0] - b[0], 2) + pow(a[1] - b[1], 2) + pow(a[2] - b[2], 2)


def nearby_cubes(a: Point3d):
    cubes = list()
    for i in range(-1, 2, 1):
        for j in range(-1, 2, 1):
            for k in range(-1, 2, 1):
                if (i, j, k) != (0, 0, 0):
                    cubes.append(v_add(a, (i, j, k)))
    return cubes


# def v_nearbycube(a,b):

rotation_matrices = {
    (0, 90): [(1, 0, 0), (0, 0, -1), (0, 1, 0)],
    (0, 180): [(1, 0, 0), (0, -1, 0), (0, 0, -1)],
    (0, 270): [(1, 0, 0), (0, 0, 1), (0, -1, 0)],
    (1, 90): [(0, 0, 1), (0, 1, 0), (-1, 0, 0)],
    (1, 180): [(-1, 0, 0), (0, 1, 0), (0, 0, -1)],
    (1, 270): [(0, 0, -1), (0, 1, 0), (1, 0, 0)],
    (2, 90): [(0, -1, 0), (1, 0, 0), (0, 0, 1)],
    (2, 180): [(-1, 0, 0), (0, -1, 0), (0, 0, 1)],
    (2, 270): [(0, 1, 0), (-1, 0, 0), (0, 0, 1)],
}


def rotate_point(point, axis, angle):
    result = None
    try:
        result = point
        if angle != 0:
            matrix = rotation_matrices[(axis, angle)]
            result = Point3d(
                sum([point[i] * matrix[0][i] for i in range(3)]),
                sum([point[i] * matrix[1][i] for i in range(3)]),
                sum([point[i] * matrix[2][i] for i in range(3)]),
            )
    except KeyError as e:
        raise ValueError(
            f"axis {axis}, angle {angle} not supported, valid axis values are 0,1,2 and valid angle values are 0,90,180,270"
        )
    return result


all_cube_rotations = [
    [(0, 0)],
    [(2, 90)],
    [(2, 180)],
    [(2, 270)],
    [(0, 90)],
    [(0, 90), (2, 90)],
    [(0, 90), (2, 180)],
    [(0, 90), (2, 270)],
    [(0, 180)],
    [(0, 180), (2, 90)],
    [(0, 180), (2, 180)],
    [(0, 180), (2, 270)],
    [(0, 270)],
    [(0, 270), (2, 90)],
    [(0, 270), (2, 180)],
    [(0, 270), (2, 270)],
    [(1, 90)],
    [(1, 90), (2, 90)],
    [(1, 90), (2, 180)],
    [(1, 90), (2, 270)],
    [(1, 270)],
    [(1, 270), (2, 90)],
    [(1, 270), (2, 180)],
    [(1, 270), (2, 270)],
]


def get_all_cube_rotations(point):
    results = list()
    for rotations in all_cube_rotations:
        new_p = Point3d._make(point)
        for axis, angle in rotations:
            new_p = rotate_point(new_p, axis, angle)
            results.append(new_p)
    return results
