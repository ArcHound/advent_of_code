# 2021-16

import logging
from dataclasses import dataclass

log = logging.getLogger("aoc_logger")


def parse_data(in_data):
    data = list()
    for line in in_data.splitlines():
        data.append(line.strip())
    return data


hexbin_table = {hex(i)[2:].upper(): bin(i)[2:].zfill(4) for i in range(16)}


@dataclass
class Packet:
    version: int
    p_type: int
    bit_r: str
    subpackets: list()
    value: int


def to_bits(line):
    return "".join([hexbin_table[x] for x in line.strip()])


def parse_packet(bits):
    version = int(bits[0:3], 2)
    p_type = int(bits[3:6], 2)
    c = 6
    result = None
    if p_type == 4:
        p = c
        buf = ""
        while bits[p] == "1":
            buf += bits[p + 1 : p + 5]
            p += 5
        buf += bits[p + 1 : p + 5]
        c = p + 5
        result = Packet(version, p_type, bits[:c], list(), int(buf, 2))
    else:
        lti = bits[c]
        c += 1
        subpackets = list()
        if lti == "0":
            total_length = int(bits[c : c + 15], 2)
            c += 15
            log.debug(f"LTI 0: {total_length} bits")
            p = c
            while p < c + total_length:
                new_p, new_c = parse_packet(bits[p:])
                subpackets.append(new_p)
                p = p + new_c
                log.debug(p)
            c = p
        else:
            no_packets = int(bits[c : c + 11], 2)
            c += 11
            log.debug(f"LTI 1: {no_packets} packets")
            for i in range(no_packets):
                new_p, new_c = parse_packet(bits[c:])
                c += new_c
                subpackets.append(new_p)
        result = Packet(version, p_type, bits[:c], subpackets, None)
    log.debug(f"{version}, {p_type}")
    log.debug(result)
    log.debug(c)
    return result, c


def count_version(packet_tree):
    result = packet_tree.version
    for p in packet_tree.subpackets:
        result += count_version(p)
    return result


def eval_packet(packet):
    for p in packet.subpackets:
        eval_packet(p)
    if packet.p_type == 0:
        packet.value = sum([p.value for p in packet.subpackets])
    elif packet.p_type == 1:
        prod = 1
        for p in packet.subpackets:
            prod *= p.value
        packet.value = prod
    elif packet.p_type == 2:
        packet.value = min([p.value for p in packet.subpackets])
    elif packet.p_type == 3:
        packet.value = max([p.value for p in packet.subpackets])
    elif packet.p_type == 5:
        packet.value = (
            1 if packet.subpackets[0].value > packet.subpackets[1].value else 0
        )
    elif packet.p_type == 6:
        packet.value = (
            1 if packet.subpackets[0].value < packet.subpackets[1].value else 0
        )
    elif packet.p_type == 7:
        packet.value = (
            1 if packet.subpackets[0].value == packet.subpackets[1].value else 0
        )


def part1(in_data, test=False):
    data = parse_data(in_data)
    total = 0
    for line in data:
        log.debug(line)
        bits = to_bits(line)
        packet_tree, remainder = parse_packet(bits)
        cv = count_version(packet_tree)
        log.debug(cv)
        total += cv
        log.debug("------------")
    return total


def part2(in_data, test=False):
    data = parse_data(in_data)
    result = 0
    for line in data:
        log.debug(line)
        bits = to_bits(line)
        packet_tree, remainder = parse_packet(bits)
        eval_packet(packet_tree)
    return packet_tree.value
