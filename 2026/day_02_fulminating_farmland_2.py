#!/usr/bin/env python3

import sys


def pattern_gen():
    pattern = "roygbv"
    while True:
        for symbol in pattern:
            yield symbol


def pattern_gen_with_start(start):
    pattern = pattern_gen()
    for symbol in pattern:
        if symbol == start:
            break
    for symbol in pattern:
        yield symbol


def robot_max_distance(line):
    freq = {}
    for symbol in line:
        freq[symbol] = freq.get(symbol, 0) + 1

    start = 'r'
    result = 0

    while len(freq):
        next_distance = {}

        for symbol in freq:
            pattern = pattern_gen_with_start(start)
            distance = 0
            while True:
                pattern_symbol = next(pattern)
                distance += 1
                if pattern_symbol == symbol:
                    break
            next_distance[symbol] = distance

        max_dist_symbol, max_dist = max(next_distance.items(), key=lambda x: x[1])
    
        if start != max_dist_symbol:
            freq[max_dist_symbol] -= 1
            result += max_dist
        else:
            result += max_dist * freq[max_dist_symbol]
            del freq[max_dist_symbol]

        start = max_dist_symbol

    return result


def test_robot_max_distance():
    assert 32 == robot_max_distance('rybryb')
    assert 33 == robot_max_distance('vrvbvg')
    assert 55 == robot_max_distance('groovyyoyo')
    assert 103 == robot_max_distance('roygbvroygbvroygbv')


def main():
    line = sys.stdin.readline().rstrip()
    result = robot_max_distance(line)
    print(result)


if __name__ == '__main__':
    main()
