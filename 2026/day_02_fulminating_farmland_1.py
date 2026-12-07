#!/usr/bin/env python3

import sys


def pattern_gen():
    pattern = "roygbv"
    while True:
        for symbol in pattern:
            yield symbol


def robot_distance(line):
    result = 0
    pattern = pattern_gen()
    _ = next(pattern)
    for symbol in line:
        while True:
            pattern_symbol = next(pattern)
            result += 1
            if pattern_symbol == symbol:
                break
    return result


def test_robot_distance():
    line = 'obbvb'
    assert 16 == robot_distance(line)


def main():
    line = sys.stdin.readline().rstrip()
    result = robot_distance(line)
    print(result)


if __name__ == '__main__':
    main()
