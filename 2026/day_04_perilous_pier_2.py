#!/usr/bin/env python3

import sys


def parse_lines(lines):
    return ''.join(line.rstrip() for line in lines)


def instructions_cnt(line):
    result = len(line)

    for repeat_step in range(1, len(line)):
        flag = True
        for i in range(repeat_step):
            symbols_set = set(
                symbol for index, symbol in enumerate(line)
                if index % repeat_step == i
            )
            if len(symbols_set) > 2:
                flag = False
                break
            if len(symbols_set) == 2 and '?' not in symbols_set:
                flag = False
                break
        if flag:
            result = repeat_step
            break

    return result


def test_instructions_cnt():
    lines = [
        'rro??',
        '?g',
        '?g???',
        '??r?????',
        '??g?',
        '??',
        'yy?v?o',
        '???v',
        'b?g??',
        '?y??v?or',
        '????r?o',
        '??',
        '?????',
        '?r??v?r',
    ]
    assert 16 == instructions_cnt(parse_lines(lines))


def main():
    lines = sys.stdin
    result = instructions_cnt(parse_lines(lines))
    print(result)


if __name__ == '__main__':
    main()
