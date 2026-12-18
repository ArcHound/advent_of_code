# 2021-24

import logging
from tqdm import tqdm

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        pre_line = line.strip().split(" ")
        entry = list()
        for x in pre_line:
            if all([c in "-0123456789" for c in x]):
                entry.append(int(x))
            else:
                entry.append(x)
        data.append(entry)
    return data


reg_map = {"w": 0, "x": 1, "y": 2, "z": 3}


def get_val(v, registers):
    if type(v) == str:
        return registers[reg_map[v]]
    else:
        return v


def run_program(program, inp_i, regs=(0, 0, 0, 0)):
    registers = list(regs)
    inp = str(inp_i)
    inp_pointer = 0
    for inst in program:
        # log.debug(inst)
        # log.debug(registers)
        if inst[0] == "inp":
            registers[reg_map[inst[1]]] = int(inp[inp_pointer])
            inp_pointer += 1
        elif inst[0] == "add":
            registers[reg_map[inst[1]]] = get_val(inst[1], registers) + get_val(
                inst[2], registers
            )
        elif inst[0] == "mul":
            registers[reg_map[inst[1]]] = get_val(inst[1], registers) * get_val(
                inst[2], registers
            )
        elif inst[0] == "div":
            registers[reg_map[inst[1]]] = get_val(inst[1], registers) // get_val(
                inst[2], registers
            )
        elif inst[0] == "mod":
            registers[reg_map[inst[1]]] = get_val(inst[1], registers) % get_val(
                inst[2], registers
            )
        elif inst[0] == "eql":
            registers[reg_map[inst[1]]] = (
                1 if get_val(inst[1], registers) == get_val(inst[2], registers) else 0
            )
        # log.debug(registers)
        # log.debug('----------')
    return tuple(registers)


def inst_to_blocks(data):
    blocks = list()
    buf = list()
    for i in data:
        if i[0] == "inp" and len(buf) > 0:
            blocks.append(buf)
            buf = [i]
        else:
            buf.append(i)
    blocks.append(buf)
    log.debug(len(blocks))
    return blocks


def block_vars(block):
    div = block[4][2] == 26
    x_var = block[5][2]
    y_var = block[15][2]
    return div, x_var, y_var


def inverse_block(z, div, x_var, y_var, inp):
    # log.debug(f"{inp},{z} -> ({div},{x_var},{y_var})")
    y = inp + y_var
    inv_z = list()
    for x in range(2):
        z_prev = None
        z_var = list()
        if x == 1:
            z_prev = (z - y) // 26 if (z - y) % 26 == 0 else None  # contradiction
            if div and z_prev is not None:
                z_prev = z_prev * 26
                for i in range(26):
                    z_var.append(z_prev + i)
            else:
                z_var.append(z_prev)
            # log.debug(f"x==1: {z_prev}")
        elif x == 0:
            if (z % 26) + x_var != inp and not div:  # contradiction
                z_prev = None
            elif (z % 26) + x_var == inp and not div:  # identity
                z_prev = z
                z_var.append(z)
            else:
                z_c = [z * 26 + i for i in range(26)]
                for nz in z_c:
                    if (nz % 26) + x_var == inp:
                        z_prev = nz
                        z_var.append(nz)
            # log.debug(f"x==0: {z_prev}")
        if z_prev is not None:
            inv_z += z_var
    # log.debug(inv_z)
    return inv_z


def calc_z_vals(blocks, inp_len):
    blocks2 = [block_vars(x) for x in blocks]
    z_vals = list()
    z_map = dict()
    div, x_var, y_var = blocks2[-1]
    for inp in range(1, 10):
        zv = inverse_block(0, div, x_var, y_var, inp)
        z_map[inp] = zv
    z_vals.append(z_map)
    log.debug(z_vals)
    for i in range(1, inp_len):
        z_map = dict()
        block_i = inp_len - i - 1  # from back
        div, x_var, y_var = blocks2[block_i]
        log.debug(blocks2[block_i])
        valid_z = list(
            set(
                [
                    z_vals[i - 1][inp][j]
                    for inp in range(1, 10)
                    for j in range(len(z_vals[i - 1][inp]))
                ]
            )
        )
        for inp in range(1, 10):
            zvl = list()
            for z in valid_z:
                zv = inverse_block(z, div, x_var, y_var, inp)
                zvl += zv
            z_map[inp] = zvl
        z_vals.append(z_map)
    return z_vals


def minmax_z_vals(blocks, z_vals, inp_len, maxval=True):
    all_digits = ""
    s_val = [0]
    first_arr = [x for x in z_vals[-1] if 0 in z_vals[-1][x]]
    first = max(first_arr) if maxval else min(first_arr)
    digit = first
    all_digits += str(first)
    target = run_program(blocks[0], first)[3]
    for i in range(1, inp_len):
        digit = ""
        valid_inps = list()
        for inp in range(1, 10):
            if target in z_vals[inp_len - i - 1][inp]:
                valid_inps.append(inp)
        digit = max(valid_inps) if maxval else min(valid_inps)
        target = run_program(blocks[i], digit, (0, 0, 0, target))[3]
        all_digits += str(digit)
    return all_digits


def part1(in_data, test=False):
    data = parse_data(in_data)
    # test is only helpful to debug instruction eval, which is done
    inp_len = 14
    # observe - there are repeating blocks
    blocks = inst_to_blocks(data)
    uniqs = list()
    # just so matches the input length
    log.debug(inp_len == len(blocks))
    # these differ only in three instructions
    #  4: div z 1 or div z 26
    #  5: add x random
    # 15: add y random
    for i in range(len(blocks[0])):
        insts = set()
        for j in range(len(blocks)):
            insts.add(tuple(blocks[j][i]))
        uniqs.append(insts)
    for uniq in uniqs:
        log.debug(uniq)
    # we can also conclude that y and x are never carried over as they are mul x 0 before use
    # here's more python-like code
    # x = 0 if (z%26)+x_var == inp else 1
    # z = z*26 if x else z
    # y = inp+y_var
    # z = z+y*x
    # reverse in inverse_block f
    # so reformulate the blocks
    # and calculate what is possible
    z_vals = calc_z_vals(blocks, inp_len)
    maxval = minmax_z_vals(blocks, z_vals, inp_len)
    return maxval


def part2(in_data, test=False):
    data = parse_data(in_data)
    inp_len = 14
    blocks = inst_to_blocks(data)
    z_vals = calc_z_vals(blocks, inp_len)
    minval = minmax_z_vals(blocks, z_vals, inp_len, False)
    return minval
