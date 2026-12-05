# 2026-05

import logging
from enum import Enum
from dataclasses import dataclass
from collections import deque

log = logging.getLogger("aoc_logger")


class ButtonType(Enum):
    append = 1
    multiply = 2
    divide = 3
    replace = 4
    octal = 5
    backspace = 6


@dataclass
class Button:
    button_type: ButtonType
    param_a: int
    param_b: int


def parse_data(in_data):
    buttons = list()
    for token in in_data.strip().split(" "):
        if token == "[bksp]":
            buttons.append(Button(ButtonType.backspace, None, None))
        elif token == "[oct]":
            buttons.append(Button(ButtonType.octal, None, None))
        elif token.startswith("[*"):
            val = int(token[2:-1])
            buttons.append(Button(ButtonType.multiply, val, None))
        elif token.startswith("[/"):
            val = int(token[2:-1])
            buttons.append(Button(ButtonType.divide, val, None))
        elif "->" in token:
            a, b = token[1:-1].split("->")
            buttons.append(Button(ButtonType.replace, int(a), int(b)))
        else:
            buttons.append(Button(ButtonType.append, int(token[1:-1]), None))
    return buttons


def possible_first_instructions(buttons):
    possible_first = list()
    for button in buttons:
        if button.button_type == ButtonType.append:
            possible_first.append(button)
        elif button.button_type == ButtonType.replace and button.param_a == 0:
            possible_first.append(button)
    return possible_first


def evaluate_single(value, ins):
    val = value
    if ins.button_type == ButtonType.append:
        val = val * 10 + ins.param_a
    elif ins.button_type == ButtonType.multiply:
        val = val * ins.param_a
    elif ins.button_type == ButtonType.divide:
        val = val // ins.param_a
    elif ins.button_type == ButtonType.octal:
        val = int(oct(val)[2:])
    elif ins.button_type == ButtonType.backspace:
        val = val // 10
    elif ins.button_type == ButtonType.replace:
        val = int(str(val).replace(str(ins.param_a), str(ins.param_b)))
    if val > 9999:
        val = value
    return val


def evaluate(order):
    val = 0
    for ins in order:
        val = evaluate_single(val, ins)
    return val


def part1(in_data, test=False):
    buttons = parse_data(in_data)
    fi = possible_first_instructions(buttons)
    nums = set()
    for i in range(len(fi)):
        for j in range(len(buttons)):
            for k in range(len(buttons)):
                order = (fi[i], buttons[j], buttons[k])
                nums.add(evaluate(order))
    return sum(list(nums))


def part2(in_data, test=False):
    buttons = parse_data(in_data)
    fi = possible_first_instructions(buttons)
    nums = set()
    queue = deque()
    for i in fi:
        queue.append(evaluate_single(0, i))
    while len(queue) > 0:
        p = queue.popleft()
        # log.debug(p)
        if p in nums:
            continue
        nums.add(p)
        for b in buttons:
            new_val = evaluate_single(p, b)
            if new_val not in nums:
                queue.append(new_val)
    return sum(list(nums))
