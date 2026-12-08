#!/usr/bin/env python3

import sys
import math


def parse_lines(lines):
    lines = [line.rstrip() for line in lines]
    pattern = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])
    return pattern, start, length


def symbol_at_position(pattern, index):
    if index < len(pattern):
        return pattern[index - 1]
    step = math.ceil(
        (-1 + math.sqrt(1 + 8 * (index - len(pattern)))) / 2
    )
    prev_len = len(pattern) + (step - 1) * step // 2
    new_part_offset = index - prev_len
    prev_index = 2 * step - new_part_offset
    return symbol_at_position(pattern, prev_index)


def password(pattern, start, length, offset=100000000000000):
    start += offset
    result = ''
    for i in range(start, start + length):
        result += symbol_at_position(pattern, i)
    return result


def test_password():
    lines = [
        'Seed: abcde',
        'Password start: 60',
        'Password length: 8',
    ]
    assert 'edebcaac' == password(*parse_lines(lines))


def main():
    lines = sys.stdin.readlines()
    result = password(*parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
