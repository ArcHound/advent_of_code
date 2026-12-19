# 2021-18

import logging

log = logging.getLogger("aoc_logger")


class Node:
    def __init__(self, left=None, right=None, value=None, parent=None, level=0):
        self.left = left
        self.right = right
        self.value = value
        self.parent = parent
        self.level = level

    def __repr__(self):
        return str(to_list(self))
        # if self.left is not None:
        #     return f"N[{self.level}]({self.left},{self.right},{'-' if self.value is None else self.value})"
        # else:
        #     return f"N[{self.level}]({self.value})"


def recurse_parse(s):
    result = list()
    if s[0] == "[":
        lvl = 0
        buf = list()
        parts = list()
        for c in s[1:-1]:
            if c == "[":
                lvl += 1
                buf.append(c)
            elif c == "]":
                lvl -= 1
                buf.append(c)
            elif c == ",":
                if lvl == 0:
                    parts.append("".join(buf))
                    buf = list()
                else:
                    buf.append(c)
            else:
                buf.append(c)
        parts.append("".join(buf))
        result = [recurse_parse(x) for x in parts]  # all inputs are valid
    elif s[0] in "0123456789":
        return int(s)
    return result


def tree_parse(ls, lvl=0):
    if type(ls) == int:
        return Node(value=ls, level=lvl)
    else:
        return Node(
            left=tree_parse(ls[0], lvl + 1), right=tree_parse(ls[1], lvl + 1), level=lvl
        )


def to_list(tree):
    if tree.left is None and tree.right is None:
        return tree.value
    else:
        return [to_list(tree.left), to_list(tree.right)]


def enparent(tree, parent):
    if tree.left is None and tree.right is None:
        tree.parent = parent
        return
    else:
        tree.parent = parent
        enparent(tree.left, tree)
        enparent(tree.right, tree)


def copy(tree):
    l = to_list(tree)
    t = tree_parse(l)
    enparent(t, None)
    return t


def order(tree):
    if tree.left is None and tree.right is None:
        yield tree
    else:
        yield from order(tree.left)
        yield from order(tree.right)


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        e = tree_parse(recurse_parse(line.strip()))
        enparent(e, None)
        data.append(e)
    return data


def reduce(tree):
    movement = True
    while movement:
        # log.debug(tree)
        movement = False
        ordered = [x for x in order(tree)]
        for i in range(len(ordered)):
            node = ordered[i]
            if node.parent is not None and node.parent.level >= 4:
                # log.debug(f"explode {node}")
                par = node.parent
                if i > 0:
                    ordered[i - 1].value += par.left.value
                if i < len(ordered) - 2:
                    ordered[i + 2].value += par.right.value
                par.left = None
                par.right = None
                par.value = 0
                movement = True
                break
        if movement:
            continue
        for i in range(len(ordered)):
            node = ordered[i]
            if node.value >= 10:
                # log.debug(f"split {node}")
                node.left = Node(
                    value=node.value // 2, level=node.level + 1, parent=node
                )
                rval = node.value // 2 + 1 if node.value % 2 == 1 else node.value // 2
                node.right = Node(value=rval, level=node.level + 1, parent=node)
                node.val = None
                movement = True
                break
    return tree


def lvl_plus(tree):
    tree.level += 1
    if tree.left is not None:
        lvl_plus(tree.left)
    if tree.right is not None:
        lvl_plus(tree.right)


def add(tree_a, tree_b):
    lvl_plus(tree_a)
    lvl_plus(tree_b)
    r = Node(left=tree_a, right=tree_b, level=0)
    tree_a.parent = r
    tree_b.parent = r
    return r


def magnitude(tree):
    if tree.value is not None and tree.left is None and tree.right is None:
        return tree.value
    else:
        return 3 * magnitude(tree.left) + 2 * magnitude(tree.right)


def part1(in_data, test=False):
    data = parse_data(in_data)
    total = data[0]
    log.debug(total)
    for i in range(1, len(data)):
        log.debug(data[i])
        total = add(total, data[i])
        total = reduce(total)
        log.debug(total)
    return magnitude(total)


def part2(in_data, test=False):
    data = parse_data(in_data)
    max_val = -1
    for i in range(len(data)):
        for j in range(i):
            v = magnitude(reduce(add(copy(data[i]), copy(data[j]))))
            if v > max_val:
                max_val = v
            v = magnitude(reduce(add(copy(data[j]), copy(data[i]))))
            if v > max_val:
                max_val = v
    return max_val
