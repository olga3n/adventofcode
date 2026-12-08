#!/usr/bin/env python3

import sys


def parse_lines(lines):
    lines = [line.rstrip() for line in lines]
    pattern = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])
    return pattern, start, length


def password(pattern, start, length):
    data = list(pattern)
    for i in range(start):
        new_part = data[0: i + 1][::-1]
        data += new_part
        if len(data) > start + length:
            break
        data = data[1:]
        start -= 1
    return ''.join(data[start - 1:start - 1 + length])


def test_password():
    lines = [
        'Seed: abcde',
        'Password start: 60',
        'Password length: 8',
    ]
    assert 'dceacbed' == password(*parse_lines(lines))


def main():
    lines = sys.stdin.readlines()
    result = password(*parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
