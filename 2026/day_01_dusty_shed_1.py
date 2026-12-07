#!/usr/bin/env python3

import sys


def parse_lines(lines):
    for line in lines:
        yield int(line.rstrip())


def most_frequent(numbers, cnt=3):
    freq = {}
    for number in numbers:
        freq[number] = freq.get(number, 0) + 1
    freq_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:cnt]
    return (x[0] for x in freq_items)


def most_frequent_product(numbers):
    result = 1
    for number in most_frequent(numbers):
        result *= number
    return result


def test_most_frequent_product():
    lines = [
        '57',
        '57',
        '55',
        '57',
        '76',
        '78',
        '57',
        '45',
        '43',
        '78',
        '43',
        '76',
        '43',
        '78',
        '57',
        '45',
        '57',
        '76',
        '43',
        '43',
        '76',
    ]
    assert 186276 == most_frequent_product(parse_lines(lines))


def main():
    lines = sys.stdin
    result = most_frequent_product(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
